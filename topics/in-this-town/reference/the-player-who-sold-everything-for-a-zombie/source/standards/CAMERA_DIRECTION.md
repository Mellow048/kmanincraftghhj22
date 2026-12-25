# Camera Direction Standard

*The camera is a storyteller — never a passive security feed. A beautiful shot that hides essential information fails.*

## 1. Use First-Person POV (`raw.pov`) When Discovery or Threat Hits!
`src/minecraft/FirstPerson.ts` renders real 1st-person POV (`pov: [{actor, f0, f1}]`) with the actor's own skin arm in camera space while following `raw.cam`. Use it for:
- **Ambush / Shock:** dog lunging straight into skeleton's face.
- **Suspense Reveal (*"Nothing."*):** golem's OWN POV turning around the oak trunk corner into empty grass before *"Nothing."* — then tilting down onto the open overflowing chest!
- **Triple Realization Lists:** when narration names 3 things (*"the chain, the hungry dog, and the crowd ignoring it"*), NEVER use one lazy wide shot! Cut rapidly between **3 distinct POV/close shots** (`"chain"` → `"hungry"` → `"crowd"`).

## 2. Vertical 9:16 Framing Math (Memorize This!)
`hfov` is narrow: at `vfov = 58°`, `half_width ≈ 0.312 × distance`.
- Tight face/object close-up: `d = 3.5–5.5m`, `fov = 40–48°`.
- Two-shot / interaction: `d = 6.5–8.5m`, `fov = 48–54°`.
- Wide group (`6–11m` span): `d = 15–20m`, `fov = 58–66°`.
- Always keep faces/heads inside `y ∈ [0.08, 0.85]` and `x ∈ [0.06, 0.94]`.

## 3. Stealth, Peeks & Tension Framing
- **Hiding:** From the seeker's side, the hiding actor must actually be **concealed** behind trunk/bushes — ducked LOW (`duck`), never standing upright in open air. Show the audience via an off-axis peek angle or clean side framing where the cover visibly separates hider and seeker.
- **Peeking:** Never shoot a flat static front shot of someone glancing down. Use a dramatic low side-angle peeking around the trunk edge (foreground vertical wood trunk framing ~30% of the lens!) as the seeker leans into frame — then hard-cut to the **seeker's POV**.

## 4. Movement, Stillness & Transitions
- **Camera Pans:** Match pan timing to action — ending on a warm reveal (e.g., dog eating from bowl → smooth slow pan LEFT revealing skeleton sitting at a wooden table eating!) gives an unforgettable emotional landing.
- **Never cut abruptly at the end.** Hold the final payoff image ~1.5–2.5s before a gentle fade.
- **Purposeful stillness:** Holds during `1.3s` silence before a reveal beat build dread. Don't jiggle the camera during dead silence.
- **Loosened rule:** Staying inside one location for a tense standoff or cave ending is **allowed** as long as framing/angle/POV changes meaningfully every 2–3.5s.
