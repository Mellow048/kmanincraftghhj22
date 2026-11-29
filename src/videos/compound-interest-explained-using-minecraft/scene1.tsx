import { storyScene } from '../../engine';
import { timing } from './kit';
import { setShot } from './stage';

const PICTURE_CAM = timing.cues.map(({id}, i) => setShot(id, i));
// Explicit cue order keeps the script-to-camera contract reviewable.
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "Two balances at the same counter",
  shots: [
    {
      cue: "1.equal",
      ...PICTURE_CAM[0],
      note: "Open both lids on the two equal starting deposits.",
      stage: PICTURE_CAM[0].stage,
    },
    {
      cue: "1.extra",
      ...PICTURE_CAM[1],
      note: "Two different piles rise from identical chests. Felint is behind the counter, not adding anything.",
      stage: PICTURE_CAM[1].stage,
    },
    {
      cue: "1.why",
      ...PICTURE_CAM[2],
      note: "Push onto 125 and the taller profit pile; Felint leans back to count.",
      stage: PICTURE_CAM[2].stage,
    },
    {
      cue: "1.title",
      ...PICTURE_CAM[3],
      note: "Compare both counters at once with the left shorter pile in front.",
      stage: PICTURE_CAM[3].stage,
    },
    {
      cue: "2.deposit",
      ...PICTURE_CAM[4],
      note: "Follow Felint carrying the deposit to the counter; two equal green stacks land.",
      stage: PICTURE_CAM[4].stage,
    },
    {
      cue: "2.same",
      ...PICTURE_CAM[5],
      note: "Same starting balance on either side; Felint points from one to the other.",
      stage: PICTURE_CAM[5].stage,
    },
    {
      cue: "2.rate",
      ...PICTURE_CAM[6],
      note: "The exchange displays the shared 25 percent demo rate.",
      stage: PICTURE_CAM[6].stage,
    },
    {
      cue: "2.demo",
      ...PICTURE_CAM[7],
      note: "Sterling points to DEMO RATE to separate the demonstration from a bank offer.",
      stage: PICTURE_CAM[7].stage,
    },
    {
      cue: "3.first",
      ...PICTURE_CAM[8],
      note: "The first equal payment falls into both trays under the bank window.",
      stage: PICTURE_CAM[8].stage,
    },
    {
      cue: "3.sixteen",
      ...PICTURE_CAM[9],
      note: "Count the four visible markers in the left payment tray.",
      stage: PICTURE_CAM[9].stage,
    },
    {
      cue: "3.eighty",
      ...PICTURE_CAM[10],
      note: "Track both dials landing at 80.",
      stage: PICTURE_CAM[10].stage,
    },
    {
      cue: "3.equal80",
      ...PICTURE_CAM[11],
      note: "Both trays and both 80 cards align in the same lens.",
      stage: PICTURE_CAM[11].stage,
    },
    {
      cue: "4.start",
      ...PICTURE_CAM[12],
      note: "Isolate the START board over the fixed 64 base.",
      stage: PICTURE_CAM[12].stage,
    },
    {
      cue: "4.flat",
      ...PICTURE_CAM[13],
      note: "A second identical pile lands; the right side waits at 80.",
      stage: PICTURE_CAM[13].stage,
    },
    {
      cue: "4.left112",
      ...PICTURE_CAM[14],
      note: "Run the left dial through 96 to 112 and leave the two equal payments beside the first.",
      stage: PICTURE_CAM[14].stage,
    },
    {
      cue: "4.stacks",
      ...PICTURE_CAM[15],
      note: "Sweep laterally over the three equal left-hand piles.",
      stage: PICTURE_CAM[15].stage,
    },
    {
      cue: "5.now",
      ...PICTURE_CAM[16],
      note: "Change sides: NOW measures the right chest at 80, not the original 64.",
      stage: PICTURE_CAM[16].stage,
    },
    {
      cue: "5.retain",
      ...PICTURE_CAM[17],
      note: "Leave the first payment seated in the right tray.",
      stage: PICTURE_CAM[17].stage,
    },
    {
      cue: "5.twenty",
      ...PICTURE_CAM[18],
      note: "Drop a visibly larger second payment and stop it at 100.",
      stage: PICTURE_CAM[18].stage,
    },
    {
      cue: "5.right100",
      ...PICTURE_CAM[19],
      note: "Keep the 100 card and the two unequal receipts in focus.",
      stage: PICTURE_CAM[19].stage,
    },
    {
      cue: "6.twentyfive",
      ...PICTURE_CAM[20],
      note: "The third and largest right-side pile lands; Felint tracks it with his eyes.",
      stage: PICTURE_CAM[20].stage,
    },
    {
      cue: "6.final",
      ...PICTURE_CAM[21],
      note: "Frame the right 125 dial in crisp profile with the growing piles.",
      stage: PICTURE_CAM[21].stage,
    },
    {
      cue: "6.compare",
      ...PICTURE_CAM[22],
      note: "Reverse to a clean comparison; the 112 and 125 sit in the same frame.",
      stage: PICTURE_CAM[22].stage,
    },
    {
      cue: "6.earned",
      ...PICTURE_CAM[23],
      note: "Keep the small, medium and large right-side payments readable in order.",
      stage: PICTURE_CAM[23].stage,
    },
    {
      cue: "7.withdraw",
      ...PICTURE_CAM[24],
      note: "The first 16 travels out of the right tray; the dial loses it.",
      stage: PICTURE_CAM[24].stage,
    },
    {
      cue: "7.reset",
      ...PICTURE_CAM[25],
      note: "Show the empty interest tray with the base balance still in place.",
      stage: PICTURE_CAM[25].stage,
    },
    {
      cue: "7.same16",
      ...PICTURE_CAM[26],
      note: "Make the now-identical 16 deposit fall into the tray again.",
      stage: PICTURE_CAM[26].stage,
    },
    {
      cue: "7.explain",
      ...PICTURE_CAM[27],
      note: "Felint points from the removed payment to the smaller new payment.",
      stage: PICTURE_CAM[27].stage,
    },
    {
      cue: "8.restore",
      ...PICTURE_CAM[28],
      note: "Reset both counters to the same starting balance.",
      stage: PICTURE_CAM[28].stage,
    },
    {
      cue: "8.follow",
      ...PICTURE_CAM[29],
      note: "Felint returns behind the middle of the counter for the comparison.",
      stage: PICTURE_CAM[29].stage,
    },
    {
      cue: "8.loop",
      ...PICTURE_CAM[30],
      note: "Close both lids into the same pose and exact camera as frame zero.",
      stage: PICTURE_CAM[30].stage,
    },
  ],
});
