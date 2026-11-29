import { storyScene, type StoryShot } from '../../engine';
import { timing } from './kit';
import { emphasisTakes, remasteredShots } from './remaster';

const MINT_CAM: Record<string, Omit<StoryShot, 'cue'>> = Object.fromEntries(
  remasteredShots.map(({cue, ...shot}) => [cue, shot]),
);
// Explicit cue order keeps the script-to-camera contract reviewable.
export const scene1 = storyScene(timing, {
  id: 'scene1', title: 'Two accounts, one experiment',
  shots: ([
    {
      cue: "1.title",
      ...MINT_CAM["1.title"],
      note: "Start on the exact title in the first frame while two different returns land in the trays.",
      stage: MINT_CAM["1.title"].stage,
    },
    {
      cue: "1.equal",
      ...MINT_CAM["1.equal"],
      note: "Watch Felint set the opening stack into a lidless tray, with his reaching arm clear of the front wall.",
      stage: MINT_CAM["1.equal"].stage,
    },
    {
      cue: "1.extra",
      ...MINT_CAM["1.extra"],
      note: "Show both machines feeding the trays after his hands are away from the balances.",
      stage: MINT_CAM["1.extra"].stage,
    },
    {
      cue: "1.why",
      ...MINT_CAM["1.why"],
      note: "Track Felint between the chests and stop when he notices the different outcome.",
      stage: MINT_CAM["1.why"].stage,
    },
    {
      cue: "2.deposit",
      ...MINT_CAM["2.deposit"],
      note: "Return to the setup as the second stack lands and the mint registers the balance.",
      stage: MINT_CAM["2.deposit"].stage,
    },
    {
      cue: "2.same",
      ...MINT_CAM["2.same"],
      note: "Match the numbers and the start stacks in one view before introducing a rate.",
      stage: MINT_CAM["2.same"].stage,
    },
    {
      cue: "2.rate",
      ...MINT_CAM["2.rate"],
      note: "Show the practical 25 percent placard behind the two identical starting amounts.",
      stage: MINT_CAM["2.rate"].stage,
    },
    {
      cue: "2.demo",
      ...MINT_CAM["2.demo"],
      note: "Sterling carries the demo-rate plate in and sets it on the center bracket.",
      stage: MINT_CAM["2.demo"].stage,
    },
    {
      cue: "3.first",
      ...MINT_CAM["3.first"],
      note: "The first equal payment falls into both trays under the bank window.",
      stage: MINT_CAM["3.first"].stage,
    },
    {
      cue: "3.sixteen",
      ...MINT_CAM["3.sixteen"],
      note: "Count the four visible markers in the left payment tray.",
      stage: MINT_CAM["3.sixteen"].stage,
    },
    {
      cue: "3.eighty",
      ...MINT_CAM["3.eighty"],
      note: "Drop to the counters after both payments land on the same round.",
      stage: MINT_CAM["3.eighty"].stage,
    },
    {
      cue: "3.equal80",
      ...MINT_CAM["3.equal80"],
      note: "Both trays and both 80 cards align in the same lens.",
      stage: MINT_CAM["3.equal80"].stage,
    },
    {
      cue: "4.start",
      ...MINT_CAM["4.start"],
      note: "Walk with Felint to the left tray and the fixed START reference beside it.",
      stage: MINT_CAM["4.start"].stage,
    },
    {
      cue: "4.flat",
      ...MINT_CAM["4.flat"],
      note: "See the second equal payment drop from the left hopper and park beside the first.",
      stage: MINT_CAM["4.flat"].stage,
    },
    {
      cue: "4.left112",
      ...MINT_CAM["4.left112"],
      note: "Land the third equal payout and read 112 on the left account.",
      stage: MINT_CAM["4.left112"].stage,
    },
    {
      cue: "4.stacks",
      ...MINT_CAM["4.stacks"],
      note: "Sweep laterally over the three equal left-hand piles.",
      stage: MINT_CAM["4.stacks"].stage,
    },
    {
      cue: "5.now",
      ...MINT_CAM["5.now"],
      note: "Change sides: NOW measures the right chest at 80, not the original 64.",
      stage: MINT_CAM["5.now"].stage,
    },
    {
      cue: "5.retain",
      ...MINT_CAM["5.retain"],
      note: "Felint considers removing the first payout, but draws his hand back empty.",
      stage: MINT_CAM["5.retain"].stage,
    },
    {
      cue: "5.twenty",
      ...MINT_CAM["5.twenty"],
      note: "Drop a visibly larger second payment and stop it at 100.",
      stage: MINT_CAM["5.twenty"].stage,
    },
    {
      cue: "5.right100",
      ...MINT_CAM["5.right100"],
      note: "Read 100 with the two unequal stacks beside it.",
      stage: MINT_CAM["5.right100"].stage,
    },
    {
      cue: "6.twentyfive",
      ...MINT_CAM["6.twentyfive"],
      note: "The third and largest right-side pile lands; Felint tracks it with his eyes.",
      stage: MINT_CAM["6.twentyfive"].stage,
    },
    {
      cue: "6.final",
      ...MINT_CAM["6.final"],
      note: "Frame the right 125 dial in crisp profile with the growing piles.",
      stage: MINT_CAM["6.final"].stage,
    },
    {
      cue: "6.compare",
      ...MINT_CAM["6.compare"],
      note: "Reverse to a clean comparison; the 112 and 125 sit in the same frame.",
      stage: MINT_CAM["6.compare"].stage,
    },
    {
      cue: "6.earned",
      ...MINT_CAM["6.earned"],
      note: "Sweep past the three payouts with their growth still visible.",
      stage: MINT_CAM["6.earned"].stage,
    },
    {
      cue: "7.withdraw",
      ...MINT_CAM["7.withdraw"],
      note: "Follow Felint’s hand as he takes the first payout, then registers the drop to sixty-four.",
      stage: MINT_CAM["7.withdraw"].stage,
    },
    {
      cue: "7.reset",
      ...MINT_CAM["7.reset"],
      note: "Show the empty interest tray with the base balance still in place.",
      stage: MINT_CAM["7.reset"].stage,
    },
    {
      cue: "7.same16",
      ...MINT_CAM["7.same16"],
      note: "Make the now-identical 16 deposit fall into the tray again.",
      stage: MINT_CAM["7.same16"].stage,
    },
    {
      cue: "7.explain",
      ...MINT_CAM["7.explain"],
      note: "Hold the removed payout outside the tray and compare it with the new one inside.",
      stage: MINT_CAM["7.explain"].stage,
    },
    {
      cue: "8.restore",
      ...MINT_CAM["8.restore"],
      note: "Set the right deposit back on the original tray to start again.",
      stage: MINT_CAM["8.restore"].stage,
    },
    {
      cue: "8.follow",
      ...MINT_CAM["8.follow"],
      note: "Read both starting balances before returning to the first action.",
      stage: MINT_CAM["8.follow"].stage,
    },
    {
      cue: "8.loop",
      ...MINT_CAM["8.loop"],
      note: "Match the frame-zero title, trays and poised emeralds to close the visual loop.",
      stage: MINT_CAM["8.loop"].stage,
    },
  ] as StoryShot[]).flatMap(shot => [shot, ...emphasisTakes.get(shot.cue) ?? []]),
});
