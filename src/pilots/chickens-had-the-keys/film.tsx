import {
  Block, ContactShadow, Dust, Glow, GodRay, LightPool, MinecraftAvatar, SolidBox,
  Torch, Tree, Vox, WindowUnit, blockedRoute, clamp01, defineFilm, easings, storyScene,
} from '../../engine';
import type { ShotSubject, Timing, Vec3 } from '../../engine';
import { Lantern, Poppy } from '../../../Topics/InThisTown';

// An explicitly requested twelve-second visual pilot, not a published topic-length film.
const id = 'chickens-had-the-keys';
const plate: Vec3 = [.87, .018, .92];
const hinge: Vec3 = [-.63, .016, 0];
const span = 1.26, height = 2.20;
const walls = [
  { name: 'left jamb', position: [-.80, 1.17, 0] as Vec3, size: [.32, 2.34, .45] as Vec3 },
  { name: 'right jamb', position: [.80, 1.17, 0] as Vec3, size: [.32, 2.34, .45] as Vec3 },
  { name: 'front crossbeam', position: [0, 2.38, 0] as Vec3, size: [5.90, .29, .49] as Vec3 },
];
const kidPath = blockedRoute('kid crosses the open gate', [[.32, .016, .72], [.11, .016, .37], [.045, .016, -.35], [.13, .016, -1.37]], walls, { radius: .22, height: 1.48 });
const henPath = blockedRoute('hen approaches the nest', [plate, [.24, .016, .81], [.04, .016, .31], [-.10, .016, -.53], [-.35, .016, -1.98]], walls, { radius: .15, height: .66 });
const ease = (t: number, a: number, b: number) => easings.inOutSine(clamp01((t - a) / (b - a)));

const World: React.FC = () => <>
  <Vox kind="grass" position={[0, -.49, 0]} size={[48, .96, 42]} />
  <Vox kind="path" position={[0, -.076, 3.35]} size={[2.55, .15, 6.7]} />
  <Vox kind="planks" position={[0, -.081, -2.62]} size={[5.6, .19, 5.24]} />
  {walls.map(w => <Vox key={w.name} kind="log" position={w.position} size={w.size} />)}
  {[-1, 1].map(side => <group key={side}>
    <Vox kind="planks" position={[side * 1.90, 1.15, 0]} size={[1.90, 2.3, .33]} tint="#ad865d" />
    <Vox kind="cobble" position={[side * 2.00, .22, .03]} size={[2.10, .44, .43]} />
    <Vox kind="log" position={[side * 2.84, 1.37, -.04]} size={[.3, 2.74, .44]} />
    <Vox kind="planks" position={[side * 2.83, 1.38, -2.67]} size={[.30, 2.76, 5.20]} />
    <WindowUnit position={[side * 1.82, 1.54, .20]} warm width={1.03} height={.83} />
    <Lantern position={[side * 1.03, 2.25, .40]} chain={.13} scale={.7} light={.7} />
  </group>)}
  <Vox kind="planks" position={[0, 1.39, -5.25]} size={[5.90, 2.78, .32]} />
  {Array.from({ length: 7 }, (_, i) => <Vox key={i} kind="planks" position={[0, 2.62 + i * .18, .39 - i * .42]} size={[6.32 - (i % 2) * .14, .19, .52]} tint={i % 2 ? '#947358' : '#775d4e'} />)}
  <Vox kind="planks" position={[0, 3.02, -3.27]} size={[6.10, .19, 4.21]} tint="#876851" />
  <Vox kind="log" position={[0, 2.75, -2.4]} size={[5.65, .18, .24]} />
  <Lantern position={[.28, 2.64, -2.04]} chain={.25} light={1.6} reach={5} />
  <Torch position={[-2.52, 1.82, -2.95]} light={1.2} />
  <Vox kind="planks" position={[-1.91, .44, -2.81]} size={[1.32, .16, .66]} />
  {[-2.37, -1.43].map(x => <Vox key={x} kind="log" position={[x,.2,-2.81]} size={[.14, .40, .15]} />)}
  <Block position={[-1.95,.67,-2.81]} size={[.57,.28,.34]} color="#ab6b30" />
  <Block position={[-1.95,.818,-2.81]} size={[.50,.035,.27]} color="#d9a94e" />
  <Vox kind="planks" position={[-1.82,.18,-4.22]} size={[1.32,.34,.78]} />
  <Vox kind="planks" position={[1.53,.18,-4.02]} size={[1.23,.34,.74]} />
  {[[-4.9, 1.4, 4.1], [4.9, -2, 4.9], [-5.7, -5.4, 5.3], [6.5, 3.4, 3.8], [3.8,-6.4,5.5]].map(([x,z,h],i) => <Tree key={i} position={[x,0,z]} height={h} leaf={i % 2 ? '#6b8a3a' : '#517d48'} />)}
  {[-2.24,-1.7,2.11,2.63,3.19].map((x,i) => <Poppy key={i} position={[x,0,1.00 + i * .43]} scale={.8 + .12 * (i % 3)} />)}
  <LightPool position={[0,.018,-1.94]} width={3.2} depth={2.9} color="#ffbc67" opacity={.21} />
  <LightPool position={[0,.003,.60]} width={3.3} depth={2.0} color="#ffdb91" opacity={.18} />
  <Glow position={[.28,2.30,-2.05]} size={.70} color="#ffc16e" opacity={.28} />
  <GodRay position={[-1.75,2.18,-1.33]} rotation={[.38,0,-.48]} width={1.6} height={3.2} color="#ffe3a6" opacity={.05} />
  <Dust position={[.04,1.54,-1.84]} area={[4.9,2.6,4.0]} count={26} size={.027} color="#ffe1a4" opacity={.38} speed={.13} seed={13} />
</>;

const IronLeaf = ({ position, rotationY }: { position: Vec3; rotationY: number }) => <group position={position} rotation-y={rotationY}>
  <Block position={[span/2,height/2,0]} size={[span,height,.09]} color="#aab5bc" roughness={.38} metalness={.42} />
  {[.44,.96,1.47,1.91].map((y,i) => <group key={y}>
    <Block position={[span/2,y,.055]} size={[1.04,i===3?.24:.35,.025]} color={i===3?'#304756':'#758592'} metalness={.34} />
    <Block position={[span/2,y+.15,.077]} size={[1.03,.035,.022]} color="#dce5e6" />
  </group>)}
  {[.23,.50,.77,1.04].map(x => <Block key={x} position={[x,1.91,.077]} size={[.047,.240,.045]} color="#c2cdd1" />)}
  {[.13,1.13].flatMap(x => [.12,1.13,2.10].map(y => <Block key={`${x}/${y}`} position={[x,y,.062]} size={[.059,.060,.041]} color="#465661" />))}
  <Block position={[1.04,1.06,.088]} size={[.12,.25,.076]} color="#38434b" />
  <Block position={[1.01,1.10,.153]} size={[.14,.065,.086]} color="#cbd0ca" />
</group>;

const Plate = ({ position, press }: { position: Vec3; press: number }) => <group position={position}>
  <Block position={[0,-.007,0]} size={[.60,.025,.53]} color="#57362c" />
  <Vox kind="planks" position={[0,.037-.028*press,0]} size={[.56,.043,.49]} tint="#d9b66a" />
  <Block position={[-.25,.035-.027*press,.14]} size={[.028,.031,.10]} color={press>.5?'#ff5e36':'#783729'} emissive={press>.5?'#ff3820':'#40120a'} emissiveIntensity={press*1.4} />
</group>;

function Hen({ position, rotationY, scale = 1, steps, peck = 0, weight = 1 }: {position: Vec3; rotationY: number; scale?: number; steps: number; peck?: number; weight?: number}) {
  const gait = Math.sin(steps * 16) * weight, rise = Math.abs(gait) * .035;
  return <group position={position} rotation-y={rotationY} scale={scale}>
    <ContactShadow position={[0,.006,0]} width={.56} depth={.45} opacity={.36} />
    {[-1,1].map(s => <group key={s} position={[s*.081,.226,.05]} rotation-x={gait*s*.72}>
      <Block position={[0,-.10,0]} size={[.049,.20,.048]} color="#db922f" />
      <Block position={[0,-.205,.036]} size={[.08,.042,.12]} color="#e2a02c" />
    </group>)}
    <group position={[0,rise,0]}>
      <Block position={[0,.34,0]} size={[.31,.30,.42]} color="#f5eee0" />
      {[-1,1].map(s => <Block key={s} position={[s*.174,.34,-.014]} size={[.061,.19,.30]} color="#ded4c7" />)}
      <Block position={[0,.46,-.19]} size={[.15,.16,.14]} color="#e9e1d2" />
      <group position={[0,.46,.19]} rotation-x={peck}>
        <Block position={[0,.11,0]} size={[.214,.30,.183]} color="#fff8e9" />
        <Block position={[0,.11,.13]} size={[.196,.083,.113]} color="#ffbf30" />
        <Block position={[0,.025,.108]} size={[.071,.103,.06]} color="#d0372a" />
        {[-1,1].map(s => <Block key={s} position={[s*.102,.19,.08]} size={[.045,.046,.039]} color="#232731" />)}
      </group>
    </group>
  </group>;
}

const scenes = [0, 2.07, 4.03, 6.20, 9.20, 12];
const cues = [
  ['gate', 'I couldn’t open our iron door.'], ['plate', 'Then she stepped on the plate.'],
  ['key', 'She left her key behind.'], ['cross', 'I followed the light inside.'], ['nest', 'Her babies were waiting.'],
];
const timing: Timing = {fps:30,duration:12,words:[], cues:cues.map(([id,text],i)=>({id,text,start:scenes[i],end:scenes[i+1]}))};
const wholeKid: ShotSubject = {key:'kid',center:[0,.73,0],size:[.64,1.48,.49],body:[.22,1.46]};
const face: ShotSubject = {...wholeKid,center:[0,1.13,0],size:[.48,.66,.48]};
const door: ShotSubject = {key:'iron',center:[span / 2,height / 2,0],size:[span,height,.14]};
const chicken: ShotSubject = {key:'hen',center:[0,.37,.04],size:[.45,.75,.66],body:[.15,.65]};
const switchBox: ShotSubject = {key:'plate',center:[0,.03,0],size:[.60,.08,.53]};
const chicks: ShotSubject = {key:'chicks',center:[.09,.24,.12],size:[1.10,.52,.94]};

function stage(time: number) {
  const press = ease(time,3.58,3.73), open = 1.54*ease(time,3.68,4.52);
  const walking = time >= 6.30 && time < 8.92;
  const kid = kidPath(ease(time,6.30,8.92));
  const push = ease(time,0,.41) * (1-ease(time,1.15,1.55));
  const kidPos: Vec3 = time >= 6.30 ? kid.position : [.32+.06*push,.016,.72-.18*push];
  const react = time >= 4.29;
  const kidYaw = time < 2.07 ? Math.PI-.21 : time < 6.3 ? 2.89 - ease(time,3.9,4.6)*1.97 : walking ? kid.rotationY : 2.99-1.95*ease(time,9.26,10.21)+.22*ease(time,10.74,11.48);
  const henIn = ease(time,8.99,11.09);
  const hen = henPath(henIn);
  const henApproach = ease(time,2.16,3.73);
  const henMark: Vec3 = time < 8.99 ? [1.62-.75*henApproach, .018+.052*henApproach, 2.28-1.36*henApproach] : hen.position;
  const henSteps = time < 8.99 ? 1.55*henApproach : 1.55+hen.animDistance;
  const henWeight = time < 8.99 ? ease(time,2.08,2.32)*(1-ease(time,3.54,3.73)) : ease(time,8.99,9.26)*(1-ease(time,10.91,11.09));
  const egg = ease(time,5.02,5.26);
  const nest = time - 9.2;
  return <>
    <IronLeaf key="iron" position={hinge} rotationY={open} />
    {/* Same binding as the visible pivot, declared at stage level so rehearsal can inspect it. */}
    <group position={hinge} rotation-y={open}><SolidBox position={[span/2,height/2,0]} size={[span,height,.10]} name="swinging iron door" /></group>
    <Plate key="plate" position={plate} press={press} />
    {[[.55,.021,.73],[.54,.021,.53],[.53,.021,.32],[.51,.021,.12]].map(([x,y,z],i) => <Block key={i} position={[x,y,z]} size={[.10,.012,.21]} color={press>.5?'#e0542a':'#6b3024'} emissive="#ed3b16" emissiveIntensity={press*.55} />)}
    {time >= 5.02 ? <group position={[plate[0]+.04, .095+.25*(1-egg) + .035*Math.sin((time-5.26)*Math.PI*8)*Math.max(0,1-(time-5.26)*6)*(time>5.26?1:0), plate[2]+.13]}>
      <Block size={[.138,.18,.128]} color="#f4e0b6" />
      <Block position={[.003,.089,0]} size={[.091,.052,.093]} color="#fff3d7" />
      <Block position={[-.069,.006,0]} size={[.013,.12,.089]} color="#dbc79c" />
    </group> : null}
    <MinecraftAvatar key="kid" position={kidPos} scale={.84} rotationY={kidYaw} outfit="tee" skin="#c98b62" hair="#382839"
      colors={{torso:'#e4aa39',arms:'skin',legs:'#334f7e'}} blink time={time}
      animation={time < 2.07 ? 'push' : walking ? 'walk' : time > 10.48 ? 'reach' : react ? 'shrug' : 'idle'}
      animDistance={walking ? kid.animDistance : 0} plantFeet blend={time<2.07 ? Math.max(.18,push) : walking ? Math.min(1,.25+Math.sin(Math.PI*ease(time,6.30,8.92))*2) : .62}
      headYaw={.16*Math.sin(time*3.2)} headPitch={time>9.2?.27*ease(time,9.27,10.36):-.08*Math.sin(time*2)}
      face={time<2.07?'frown':time<4.28?'uneasy':time<8.9?'wow':'smile'} />
    <Hen key="hen" position={henMark} rotationY={time<8.99?-2.64+.31*ease(time,4.70,5.02):hen.rotationY} steps={henSteps} weight={henWeight}
      peck={.62*ease(time,3.43,3.65)*(1-ease(time,3.65,3.93))+.46*ease(time,10.98,11.41)} />
    <group key="chicks" position={[-.45,.016,-2.12]}>
      {[[-.37,.09],[.12,-.12],[.41,.18]].map(([x,z],i) => {
        const k=clamp01((nest-.23-i*.17)*1.22);
        return <Hen key={i} position={[x+.12*k,Math.abs(Math.sin(k*6.28))*.082,z+.25*k]} rotationY={.34+i*.73+.2*k} scale={.51+i*.025} steps={k*.28} weight={1-k} peck={.4*Math.max(0,Math.sin(time*6+i))} />;
      })}
    </group>
  </>;
}

const scene = storyScene(timing, {id:'the-coop',title:'The key to the coop',shots:[
  {cue:'gate',from:[3.05,1.79,4.55],to:[2.49,1.77,4.07],target:[.09,1.18,.18],fov:47, ease:'inOutSine', grade:'vibrant-day',subjects:[face,door],note:'Start on the clenched kid and iron door. The door will not open by hand.',stage:t=>stage(t)},
  {cue:'plate',from:[2.42,1.16,3.64],to:[1.83,1.04,3.20],target:[1.21,.44,1.67],targetTo:[.88,.42,.99],fov:54,ease:'inOutSine',subjects:[chicken,switchBox],note:'Follow the waddle to the wooden plate; see the feet and redstone switch together.',stage:t=>stage(t+scenes[1])},
  {cue:'key',from:[2.83,1.76,4.76],to:[2.39,1.65,4.48],target:[.21,1.08,.27],fov:49,ease:'inOutSine',subjects:[face,door,{key:'plate',center:[0,.03,0],size:[.60,.08,.53]}],note:'The iron leaf turns inward; the kid catches the glow and an egg lands to keep the plate held.',stage:t=>stage(t+scenes[2])},
  {cue:'cross',from:[2.19,1.98,4.98],to:[1.72,1.82,4.17],target:[.04,1.01,.12],targetTo:[.08,.97,-.81],fov:47,ease:'inOutSine',subjects:[wholeKid],note:'Follow from behind: feet cross the same sill with the iron leaf parked to their left.',stage:t=>stage(t+scenes[3])},
  {cue:'nest',from:[.50,1.71,-4.79],to:[.42,1.49,-4.76],target:[-.29,.84,-1.83],targetTo:[-.29,.82,-1.82],fov:59,ease:'inOutSine',grade:'lantern-story',subjects:[face,chicks,{...chicken,active:[1.11,2.8]}],note:'Reverse into warm light. The kid crouches toward the mother and the chicks hurry out to meet her.',stage:t=>stage(t+scenes[4])},
]});

export const film = defineFilm({id,title:'In This Town, the Chickens Had the Keys — Picture Pilot',pictureCheck:true,
  look:'overworld-golden',post:{shaders:'vibrant-day',exposure:1.09},audio:{src:`audio/${id}/pilot.wav`},World,scenes:[scene],
});
