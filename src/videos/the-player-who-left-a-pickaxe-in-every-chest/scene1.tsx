import { storyScene, type StoryShot } from '../../engine';
import { timing } from './kit';
import { setShot } from './stage';
import { beforeSlip, finnHolds, finnReturns, followTorch, lostTool, makesItOut, nextPlayer, openingRetakes, paceMira, payoffRetakes, punchInOpen, spareReveal } from './remaster';

const PICTURE_CAM = (id:string) => setShot(id, timing.cues.findIndex(cue => cue.id === id));
// Explicit cue order keeps the script-to-camera contract reviewable.
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "A spare pickaxe",
  shots: ([
    {
      cue: "1.leave",
      ...PICTURE_CAM("1.leave"),
      note: "See the last iron pickaxe drop into the trail chest in the opening frame.",
      stage: PICTURE_CAM("1.leave").stage,
    },
    {
      cue: "1.trail",
      ...PICTURE_CAM("1.trail"),
      note: "Follow Mira to another chest so the mine trail is visibly a chain of stops.",
      stage: PICTURE_CAM("1.trail").stage,
    },
    {
      cue: "1.last",
      ...PICTURE_CAM("1.last"),
      note: "Follow Mira leaving with nothing in her hands while the chest stays behind.",
      stage: PICTURE_CAM("1.last").stage,
    },
    {
      cue: "1.question",
      ...PICTURE_CAM("1.question"),
      note: "Push onto the lone pick and the FREE plate.",
      stage: PICTURE_CAM("1.question").stage,
    },
    {
      cue: "2.shortage",
      ...PICTURE_CAM("2.shortage"),
      note: "Follow a miner past the bare wall where the ore was.",
      stage: PICTURE_CAM("2.shortage").stage,
    },
    {
      cue: "2.accuse",
      ...PICTURE_CAM("2.accuse"),
      note: "Keep Mira and the accusing miner in one shot above the store chest.",
      stage: PICTURE_CAM("2.accuse").stage,
    },
    {
      cue: "2.hands",
      ...PICTURE_CAM("2.hands"),
      note: "Move toward Mira’s open hands rather than a scoreboard.",
      stage: PICTURE_CAM("2.hands").stage,
    },
    {
      cue: "2.two",
      ...PICTURE_CAM("2.two"),
      note: "Look down into the opening chest as two iron tools come into view.",
      stage: PICTURE_CAM("2.two").stage,
    },
    {
      cue: "2.staff",
      ...PICTURE_CAM("2.staff"),
      note: "The tools move out toward the miner as the Staff Only sign goes up.",
      stage: PICTURE_CAM("2.staff").stage,
    },
    { ...beforeSlip, cue: "3.brother",
      from:[2.98,1.94,-.96],
      to:[2.75,1.78,-.77],
      target:[-.18,.84,.64],
      note: "Cut straight into the mine. Finn tests the ore at the shaft lip; a chip drops past him.", stage: beforeSlip.stage },
    { ...lostTool, cue: "3.quit",
      from:[3.98,1.66,-.81],
      to:[3.68,.73,-.92],
      target:[.03,.74,.88],
      note: "Finn reaches the lip. His boot slips and the iron pick falls away before the respawn.", stage: lostTool.stage },
    { ...followTorch, cue: "3.need",
      from:[1.32,1.86,4.68],
      to:[1.24,1.72,4.13],
      target:[.59,.96,1.09],
      note: "Finn respawns without the tool, spots the only lit torch, and follows it to a closed chest.", stage: followTorch.stage },
    { ...spareReveal, cue: "4.stranger",
      from:[-1.61,2.78,2.23],
      to:[-1.28,2.54,2.03],
      target:[.17,.66,-.22],
      note: "Cut in as Finn lifts the lid. An iron head—not a sign or a sad reaction—is the reveal.", stage: spareReveal.stage },
    { ...makesItOut, cue: "4.promise",
      from:[.37,2.02,5.82],
      to:[.29,1.78,5.24],
      target:[-.32,.93,-.58],
      note: "Finn walks out of the mine holding the spare. Mira sees his iron pick, then looks toward the trail chests.", stage: makesItOut.stage },
    {
      cue: "5.empty",
      ...PICTURE_CAM("5.empty"),
      note: "The night lid opens on empty boards.",
      stage: PICTURE_CAM("5.empty").stage,
    },
    {
      cue: "5.notice",
      ...PICTURE_CAM("5.notice"),
      note: "Track across the Staff Only plaque, then reveal the empty chest.",
      stage: PICTURE_CAM("5.notice").stage,
    },
    {
      cue: "5.broke",
      ...PICTURE_CAM("5.broke"),
      note: "Frame the trapped player against cold stone as the chat speaks.",
      stage: PICTURE_CAM("5.broke").stage,
    },
    {
      cue: "5.spare",
      ...PICTURE_CAM("5.spare"),
      note: "Mira searches the trail past the empty chest and finds no spare.",
      stage: PICTURE_CAM("5.spare").stage,
    },
    {
      cue: "5.guide",
      ...PICTURE_CAM("5.guide"),
      note: "The tool crosses into the other miner’s hands before the two walk toward light.",
      stage: PICTURE_CAM("5.guide").stage,
    },
    {
      cue: "6.owner",
      ...PICTURE_CAM("6.owner"),
      note: "Travel with the Owner as he turns to see them emerging from the mine.",
      stage: PICTURE_CAM("6.owner").stage,
    },
    {
      cue: "6.bench",
      ...PICTURE_CAM("6.bench"),
      note: "The old sign comes down as the crafting station lands at the entrance.",
      stage: PICTURE_CAM("6.bench").stage,
    },
    {
      cue: "6.iron",
      ...PICTURE_CAM("6.iron"),
      note: "An iron ingot drops onto the station instead of sitting in another chest.",
      stage: PICTURE_CAM("6.iron").stage,
    },
    {
      cue: "6.lights",
      ...PICTURE_CAM("6.lights"),
      note: "The builder sets and lights the nearest torch; the next station glows behind it.",
      stage: PICTURE_CAM("6.lights").stage,
    },
    {
      cue: "6.sign",
      ...PICTURE_CAM("6.sign"),
      note: "The old accuser posts the new Take One / Leave One sign.",
      stage: PICTURE_CAM("6.sign").stage,
    },
    {
      cue: "6.share",
      ...PICTURE_CAM("6.share"),
      note: "Finish the new sign as the chest opens for any miner who needs a tool.",
      stage: PICTURE_CAM("6.share").stage,
    },
    { ...finnReturns, cue: "7.login",
      from:[-3.65,2.17,4.71],
      to:[-3.29,1.97,3.62],
      target:[-.51,.83,4.87],
      note: "Run beside Finn down the actual trail. Cut to the opposing lane at the chest.", stage: finnReturns.stage },
    {
      cue: "7.race",
      ...PICTURE_CAM("7.race"),
      note: "Two players hurry in separate lanes toward the publicly lit tool station.",
      stage: PICTURE_CAM("7.race").stage,
    },
    {
      cue: "7.one",
      ...PICTURE_CAM("7.one"),
      note: "Open the replenished chest to one pick exactly.",
      stage: PICTURE_CAM("7.one").stage,
    },
    {
      cue: "7.take",
      ...PICTURE_CAM("7.take"),
      note: "One pick comes out, then two come back into the same frame.",
      stage: PICTURE_CAM("7.take").stage,
    },
    { ...finnHolds, cue: "7.twoBack",
      from:[.37,2.55,4.00],
      to:[.42,2.43,3.78],
      target:[.60,.77,.36],
      note: "Both tools stay seated in the chest as Finn takes the lid grip.", stage: finnHolds.stage },
    { ...nextPlayer, cue: "7.putAway",
      from:[-.03,2.63,6.70],
      to:[.06,2.40,6.32],
      target:[-.21,.81,.86],
      note: "Reverse from behind the next player as they approach. Finn never takes either of the tools.", stage: nextPlayer.stage },
    {
      cue: "7.subscribe",
      ...PICTURE_CAM("7.subscribe"),
      note: "Hold the payoff on the two tools and the sign while the new miner steps away.",
      stage: PICTURE_CAM("7.subscribe").stage,
    },
  ] satisfies StoryShot[]).flatMap(shot => {
    if(shot.cue==='1.leave')return punchInOpen;
    const opening = openingRetakes.find(take => take.cue === shot.cue);
    const retakes = payoffRetakes.get(shot.cue);
    const clock=timing.cues.find(c=>c.id===shot.cue)!;
    return (opening ? [opening] : retakes ?? [shot]).flatMap(take=>paceMira(take,clock.end-clock.start));
  }),
});
