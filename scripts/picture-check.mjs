// CPU-only preflight. The camera comes from the same sampler as the renderer.
import { Box3, Euler, Matrix4, PerspectiveCamera, Quaternion, Vector3 } from 'three';

const vec = p => new Vector3(...p);
const unit = [1, 1, 1];
const zero = [0, 0, 0];
const isVec = p => Array.isArray(p) && p.length === 3 && p.every(Number.isFinite);
const type = el => typeof el.type === 'string' ? el.type : el.type?.displayName || el.type?.name;
const corners = (center, size) => [-1, 1].flatMap(x => [-1, 1].flatMap(y => [-1, 1].map(z =>
  vec([x, y, z].map((sign, i) => center[i] + sign * size[i] / 2)),
)));

function matrix(props) {
  const rot = isVec(props.rotation) ? [...props.rotation] : [...zero];
  rot[0] = props['rotation-x'] ?? rot[0];
  rot[1] = props.rotationY ?? props['rotation-y'] ?? rot[1];
  rot[2] = props['rotation-z'] ?? rot[2];
  const size = typeof props.scale === 'number' ? unit.map(() => props.scale) : props.scale;
  return new Matrix4().compose(
    vec(isVec(props.position) ? props.position : zero),
    new Quaternion().setFromEuler(new Euler(...rot)), vec(isVec(size) ? size : unit),
  );
}

function stageContents(node, subjects, found, solids, parent = new Matrix4()) {
  if (Array.isArray(node)) {
    for (const child of node) stageContents(child, subjects, found, solids, parent);
    return;
  }
  if (!node?.$$typeof || !node.props || node.props.visible === false) return;
  const name = type(node);
  const local = parent.clone().multiply(matrix(node.props));
  if (node.key != null && subjects.has(node.key)) {
    found.set(node.key, [...(found.get(node.key) ?? []), { local, node }]);
  }
  if (name === 'SolidBox' && isVec(node.props.size)) {
    const box = new Box3().setFromPoints(corners(zero, node.props.size).map(c => c.applyMatrix4(local)));
    solids.push({ box, name: node.props.name ?? name, blocksCamera: node.props.blocksCamera !== false, moving: true });
  }
  // Fragments and R3F groups are transparent to traversal. Don't invoke React
  // components: they're allowed to use hooks and their rendered result may differ.
  if (name === 'group' || node.type === Symbol.for('react.fragment')) {
    stageContents(node.props.children, subjects, found, solids, local);
  }
}

// Open-volume segment test; contact (e.g. feet on a floor) is legal.
function hits(from, to, box, xz = 0, under = 0, over = 0, start = 0, end = 1) {
  const axes = ['x', 'y', 'z'];
  for (const axis of axes) {
    const lo = box.min[axis] - (axis === 'y' ? under : xz) + 1e-6;
    const hi = box.max[axis] + (axis === 'y' ? over : xz) - 1e-6;
    if (lo >= hi) return false;
    const at = from[axis], d = to[axis] - at;
    if (Math.abs(d) < 1e-9) {
      if (at <= lo || at >= hi) return false;
    } else {
      const a = (lo - at) / d, b = (hi - at) / d;
      start = Math.max(start, Math.min(a, b));
      end = Math.min(end, Math.max(a, b));
      if (start >= end) return false;
    }
  }
  return true;
}

function bodiesCross(a, b, previous) {
  const rel = (ap, bp) => ap.clone().sub(bp);
  const now = rel(a.pos, b.pos), prior = rel(previous.get(a.key)?.pos ?? a.pos, previous.get(b.key)?.pos ?? b.pos);
  // Clip the interval to times the vertical bodies overlap, then minimize horizontal distance.
  const vy = now.y - prior.y;
  let start = 0, end = 1;
  if (Math.abs(vy) < 1e-9) {
    if (prior.y >= b.height || prior.y <= -a.height) return false;
  } else {
    const t0 = (-a.height - prior.y) / vy, t1 = (b.height - prior.y) / vy;
    start = Math.max(start, Math.min(t0, t1));
    end = Math.min(end, Math.max(t0, t1));
    if (start >= end) return false;
  }
  const dx = now.x - prior.x, dz = now.z - prior.z, len = dx * dx + dz * dz;
  const u = len < 1e-10 ? start : Math.max(start, Math.min(end, -(prior.x * dx + prior.z * dz) / len));
  return Math.hypot(prior.x + u * dx, prior.z + u * dz) < a.radius + b.radius - 1e-6;
}

export function pictureCheck({ shot, fps, aspect, first, last, stageAt, cameraAt, solids, report, print, clockMotion }) {
  if (!Array.isArray(shot.subjects) || !shot.subjects.length || !stageAt) {
    report(first, 'Declare subjects and return their keyed elements from storyScene stage.');
    return 0;
  }
  const subjects = new Map();
  for (const d of shot.subjects) {
    if (!d?.key || subjects.has(d.key) || !isVec(d.center) || !isVec(d.size) || d.size.some(s => s <= 0) ||
      (d.body && (!Array.isArray(d.body) || d.body.length !== 2 || d.body.some(s => !Number.isFinite(s) || s <= 0))) ||
      (d.active && (!Array.isArray(d.active) || d.active.length !== 2 || !d.active.every(Number.isFinite) || d.active[0] < 0 || d.active[1] <= d.active[0]))) {
      report(first, 'Invalid or duplicate shot subject. Use a unique JSX key and positive bounds.');
      return 0;
    }
    subjects.set(d.key, d);
  }
  const focus = shot.focus ?? [];
  const invalidFocus = focus.some(f => !f || !subjects.has(f.key) ||
    !Array.isArray(f.minFill) || f.minFill.length !== 2 || !f.minFill.every(v => Number.isFinite(v) && v > 0 && v < 1) ||
    (f.during && (!Array.isArray(f.during) || f.during.length !== 2 || !f.during.every(Number.isFinite) ||
      f.during[0] < 0 || f.during[1] <= f.during[0] || f.during[1] > shot.dur + 1e-6)));
  if (invalidFocus) {
    report(first, 'Focus must name a declared subject, specify positive frame fractions, and fit inside the take.');
    return 0;
  }
  const seenFocus = new Set();
  const sent = new Set(), seen = new Set();
  const warn = (code, frame, message) => {
    if (!sent.has(code)) { sent.add(code); report(frame, message); }
  };
  let previousEye, previousBodies = new Map(), previousVisible = new Map(), stageMoves = false, cameraMoves = false;
  const camera = new PerspectiveCamera(38, aspect, .22, 140);
  let openingPose;
  for (let frame = first; frame <= last; frame++) {
    const seconds = frame / fps;
    const { position, target, roll, fov } = cameraAt(shot, seconds, aspect);
    if (![...position, ...target, fov, roll].every(Number.isFinite) || position.distanceToSquared(target) < 1e-8 || fov <= 0 || fov >= 180) {
      warn('lens', frame, 'Invalid camera pose: lens coincides with the aim point or has invalid coordinates/FOV.');
      continue;
    }
    camera.position.copy(position);
    camera.lookAt(target);
    camera.rotateZ(roll);
    camera.fov = fov;
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld(true);
    openingPose ??= { eye: position.clone(), rotation: camera.quaternion.clone(), fov };
    cameraMoves ||= position.distanceTo(openingPose.eye) >= .25 || camera.quaternion.angleTo(openingPose.rotation) >= Math.PI / 60 || Math.abs(fov - openingPose.fov) >= 3;
    const local = seconds - shot.at;
    const found = new Map(), localSolids = [];
    stageContents(stageAt(local), subjects, found, localSolids);
    const all = [...solids, ...localSolids];
    const blocker = all.find(({ box, blocksCamera, moving }) => blocksCamera && hits(moving ? position : previousEye ?? position, position, box, .22, .22, .22));
    if (blocker) warn('camera', frame, `Camera path clips ${blocker.name}. Reroute the lens or cut across the obstruction; don't rely on auto-rescue.`);
    previousEye = position;
    const currentBodies = new Map(), visible = new Map(), focusSizes = new Map();
    let expected = 0;
    for (const d of subjects.values()) {
      if (d.active && (local + 1e-6 < d.active[0] || local + 1e-6 >= d.active[1])) continue;
      expected++;
      seen.add(d.key);
      const matches = found.get(d.key) ?? [];
      if (matches.length !== 1) {
        warn(`missing:${d.key}`, frame, `Required subject '${d.key}' ${matches.length ? 'is duplicated' : 'is missing from the visible stage'}.`);
        continue;
      }
      const { local: transform, node } = matches[0];
      const volume = corners(d.center, d.size).map(c => c.applyMatrix4(transform));
      const ndc = volume.map(p => p.clone().project(camera));
      const span = axis => Math.max(...ndc.map(p => p[axis])) - Math.min(...ndc.map(p => p[axis]));
      if (ndc.some(p => ![...p].every(Number.isFinite) || p.z < -1 || p.z > 1 || Math.abs(p.x) > .94 || Math.abs(p.y) > .94)) {
        const edges = [['left', p => p.x < -.94], ['right', p => p.x > .94], ['top', p => p.y > .94], ['bottom', p => p.y < -.94], ['depth', p => p.z < -1 || p.z > 1]].filter(([, test]) => ndc.some(test)).map(([side]) => side);
        warn(`frame:${d.key}`, frame, `Required subject '${d.key}' leaves the 9:16 safe frame (${edges.join(', ') || 'invalid projection'}). Re-aim, widen or stage subjects in depth.`);
      } else {
        focusSizes.set(d.key, [span('x') / 2, span('y') / 2]);
        if (Math.max(span('x'), span('y')) < .10) warn(`tiny:${d.key}`, frame, `Required subject '${d.key}' is too small to read on a phone.`);
        if (!d.occlusion?.trim()) {
          const targets = [-.32, 0, .32].map(y => vec([d.center[0], d.center[1] + d.size[1] * y, d.center[2]]).applyMatrix4(transform));
          const covers = targets.map(targetPoint => all.find(({ box, blocksCamera }) => blocksCamera && !box.containsPoint(targetPoint) && hits(position, targetPoint, box, 0, 0, 0, .002, .995)));
          if (covers.filter(Boolean).length >= 2) warn(`hidden:${d.key}`, frame, `Required subject '${d.key}' is occluded by ${covers.find(Boolean).name}. Change the camera/staging or document an intentional occlusion.`);
        }
        const state = { stamp: print(node), node, pose: transform.elements };
        const old = previousVisible.get(d.key);
        if (old && (old.stamp !== state.stamp || state.pose.some((v, k) => Math.abs(v - old.pose[k]) > .002) || clockMotion(old.node, node))) stageMoves = true;
        visible.set(d.key, state);
      }
      if (d.body) {
        const scale = new Vector3().setFromMatrixScale(transform);
        const body = { key: d.key, pos: new Vector3().setFromMatrixPosition(transform), radius: d.body[0] * Math.max(scale.x, scale.z), height: d.body[1] * scale.y };
        const prior = previousBodies.get(d.key)?.pos ?? body.pos;
        const crossed = all.find(({ box, moving }) => hits(moving ? body.pos : prior, body.pos, box, body.radius, body.height, -.024));
        if (crossed) warn(`body:${d.key}`, frame, `Actor '${d.key}' intersects ${crossed.name}. Route the feet/body around the solid or correct its bounds.`);
        for (const b of currentBodies.values()) {
          if (bodiesCross(body, b, previousBodies)) warn(`pair:${d.key}:${b.key}`, frame, `Actors '${d.key}' and '${b.key}' intersect. Separate their routes or use contact-sized body bounds.`);
        }
        currentBodies.set(d.key, body);
      }
    }
    for (const [i, f] of focus.entries()) {
      if (f.during && (local + 1e-6 < f.during[0] || local + 1e-6 >= f.during[1])) continue;
      seenFocus.add(i);
      const size = focusSizes.get(f.key);
      if (!size) warn(`focus-hidden:${i}`, frame, `Focal detail '${f.key}' is not framed during its story beat.`);
      else if (size.some((v,k) => v < f.minFill[k])) {
        const percent = a => a.map(v => `${(v * 100).toFixed(1)}%`).join(' × ');
        warn(`focus-tiny:${i}`, frame, `Focal detail '${f.key}' fills ${percent(size)} of frame; the shot calls for ${percent(f.minFill)}. Reframe the detail, not its declared bounds.`);
      }
    }
    if (!expected) warn('empty', frame, 'No required visible subject at this frame; key the opening object or action until the reveal.');
    previousBodies = currentBodies;
    previousVisible = visible;
  }
  for (const key of subjects.keys()) if (!seen.has(key)) report(first, `Subject '${key}' is never active on an output frame.`);
  for (const [i, f] of focus.entries()) if (!seenFocus.has(i)) report(first, `Focus window for '${f.key}' contains no output frames.`);
  if (shot.stillReason === 'camera-reveal' && !cameraMoves) report(first, 'A camera-reveal needs visible camera travel, pan or focal change.');
  if (!stageMoves && !['held-beat', 'camera-reveal'].includes(shot.stillReason)) report(first, 'No visible subject motion evidenced. Animate the action/prop on its cue or document a held beat/camera reveal.');
  return last - first + 1;
}
