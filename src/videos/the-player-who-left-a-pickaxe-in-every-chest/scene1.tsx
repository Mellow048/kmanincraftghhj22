import { storyScene } from '../../engine';
import { timing } from './kit';
import { setShot } from './stage';
import { afterProof, lostTool, openingRetakes, paceMira, payoffRetakes, punchInOpen } from './remaster';

const PICTURE_CAM = timing.cues.map(({id}, i) => setShot(id, i));
// Explicit cue order keeps the script-to-camera contract reviewable.
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "A spare pickaxe",
  shots: ([
    {
      cue: "1.leave",
      ...PICTURE_CAM[0],
      note: "See the last iron pickaxe drop into the trail chest in the opening frame.",
      stage: PICTURE_CAM[0].stage,
    },
    {
      cue: "1.trail",
      ...PICTURE_CAM[1],
      note: "Follow Mira to another chest so the mine trail is visibly a chain of stops.",
      stage: PICTURE_CAM[1].stage,
    },
    {
      cue: "1.last",
      ...PICTURE_CAM[2],
      note: "Follow Mira leaving with nothing in her hands while the chest stays behind.",
      stage: PICTURE_CAM[2].stage,
    },
    {
      cue: "1.question",
      ...PICTURE_CAM[3],
      note: "Push onto the lone pick and the FREE plate.",
      stage: PICTURE_CAM[3].stage,
    },
    {
      cue: "2.shortage",
      ...PICTURE_CAM[4],
      note: "Follow a miner past the bare wall where the ore was.",
      stage: PICTURE_CAM[4].stage,
    },
    {
      cue: "2.accuse",
      ...PICTURE_CAM[5],
      note: "Keep Mira and the accusing miner in one shot above the store chest.",
      stage: PICTURE_CAM[5].stage,
    },
    {
      cue: "2.hands",
      ...PICTURE_CAM[6],
      note: "Move toward Mira’s open hands rather than a scoreboard.",
      stage: PICTURE_CAM[6].stage,
    },
    {
      cue: "2.two",
      ...PICTURE_CAM[7],
      note: "Look down into the opening chest as two iron tools come into view.",
      stage: PICTURE_CAM[7].stage,
    },
    {
      cue: "2.staff",
      ...PICTURE_CAM[8],
      note: "The tools move out toward the miner as the Staff Only sign goes up.",
      stage: PICTURE_CAM[8].stage,
    },
    {
      cue: "3.brother",
      ...PICTURE_CAM[9],
      note: "Reveal the brother and Mira next to the computer, hands away from the keys.",
      stage: PICTURE_CAM[9].stage,
    },
    {
      cue: "3.quit",
      ...PICTURE_CAM[10],
      note: "The young player slips off the lit edge; cut away before landing.",
      stage: PICTURE_CAM[10].stage,
    },
    {
      cue: "3.lost",
      ...PICTURE_CAM[11],
      note: "Follow the boy looking the wrong way down a second matching tunnel arch.",
      stage: PICTURE_CAM[11].stage,
    },
    {
      cue: "3.need",
      ...PICTURE_CAM[12],
      note: "The boy reaches toward the rock and has no tool in his hand.",
      stage: PICTURE_CAM[12].stage,
    },
    {
      cue: "4.desk",
      ...PICTURE_CAM[13],
      note: "The brother turns away from the monitor and raises the drawing.",
      stage: PICTURE_CAM[13].stage,
    },
    {
      cue: "4.drawing",
      ...PICTURE_CAM[14],
      note: "Tilt down to the hand-drawn chest and single pickaxe.",
      stage: PICTURE_CAM[14].stage,
    },
    {
      cue: "4.stranger",
      ...PICTURE_CAM[15],
      note: "Match the drawing to the actual chest and one iron tool left inside.",
      stage: PICTURE_CAM[15].stage,
    },
    {
      cue: "4.promise",
      ...PICTURE_CAM[16],
      note: "Let the paper lower slowly while he points to the pickaxe drawing.",
      stage: PICTURE_CAM[16].stage,
    },
    {
      cue: "5.empty",
      ...PICTURE_CAM[17],
      note: "The night lid opens on empty boards.",
      stage: PICTURE_CAM[17].stage,
    },
    {
      cue: "5.notice",
      ...PICTURE_CAM[18],
      note: "Track across the Staff Only plaque, then reveal the empty chest.",
      stage: PICTURE_CAM[18].stage,
    },
    {
      cue: "5.broke",
      ...PICTURE_CAM[19],
      note: "Frame the trapped player against cold stone as the chat speaks.",
      stage: PICTURE_CAM[19].stage,
    },
    {
      cue: "5.spare",
      ...PICTURE_CAM[20],
      note: "Mira searches the trail past the empty chest and finds no spare.",
      stage: PICTURE_CAM[20].stage,
    },
    {
      cue: "5.guide",
      ...PICTURE_CAM[21],
      note: "The tool crosses into the other miner’s hands before the two walk toward light.",
      stage: PICTURE_CAM[21].stage,
    },
    {
      cue: "6.owner",
      ...PICTURE_CAM[22],
      note: "Travel with the Owner as he turns to see them emerging from the mine.",
      stage: PICTURE_CAM[22].stage,
    },
    {
      cue: "6.bench",
      ...PICTURE_CAM[23],
      note: "The old sign comes down as the crafting station lands at the entrance.",
      stage: PICTURE_CAM[23].stage,
    },
    {
      cue: "6.iron",
      ...PICTURE_CAM[24],
      note: "An iron ingot drops onto the station instead of sitting in another chest.",
      stage: PICTURE_CAM[24].stage,
    },
    {
      cue: "6.lights",
      ...PICTURE_CAM[25],
      note: "The builder sets and lights the nearest torch; the next station glows behind it.",
      stage: PICTURE_CAM[25].stage,
    },
    {
      cue: "6.sign",
      ...PICTURE_CAM[26],
      note: "The old accuser posts the new Take One / Leave One sign.",
      stage: PICTURE_CAM[26].stage,
    },
    {
      cue: "6.share",
      ...PICTURE_CAM[27],
      note: "Finish the new sign as the chest opens for any miner who needs a tool.",
      stage: PICTURE_CAM[27].stage,
    },
    {
      cue: "7.login",
      ...PICTURE_CAM[28],
      note: "The boy steps back toward the monitor, holding the drawing at his side.",
      stage: PICTURE_CAM[28].stage,
    },
    {
      cue: "7.race",
      ...PICTURE_CAM[29],
      note: "Two players hurry in separate lanes toward the publicly lit tool station.",
      stage: PICTURE_CAM[29].stage,
    },
    {
      cue: "7.one",
      ...PICTURE_CAM[30],
      note: "Open the replenished chest to one pick exactly.",
      stage: PICTURE_CAM[30].stage,
    },
    {
      cue: "7.take",
      ...PICTURE_CAM[31],
      note: "One pick comes out, then two come back into the same frame.",
      stage: PICTURE_CAM[31].stage,
    },
    {
      cue: "7.twoBack",
      ...PICTURE_CAM[32],
      note: "Follow the drawing as the boy sets it flat and lets go.",
      stage: PICTURE_CAM[32].stage,
    },
    {
      cue: "7.putAway",
      ...PICTURE_CAM[33],
      note: "See the boy beside the other player, both still at the now-stocked trail station.",
      stage: PICTURE_CAM[33].stage,
    },
    {
      cue: "7.subscribe",
      ...PICTURE_CAM[34],
      note: "Hold the payoff on the two tools and the sign while the new miner steps away.",
      stage: PICTURE_CAM[34].stage,
    },
  ]).flatMap(shot => {
    if(shot.cue==='1.leave')return punchInOpen;
    if(shot.cue==='3.quit')return [lostTool];
    const opening = openingRetakes.find(take => take.cue === shot.cue);
    const retakes = payoffRetakes.get(shot.cue);
    if (shot.cue === "7.twoBack" && retakes) return [...retakes, afterProof(shot)];
    const clock=timing.cues.find(c=>c.id===shot.cue)!;
    return (opening ? [opening] : retakes ?? [shot]).flatMap(take=>paceMira(take,clock.end-clock.start));
  }),
});
