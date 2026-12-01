import { defineFilm } from '../../engine';
import { scene1, timing } from './scene1';
import { World } from './world';

// Only the voiced opening is staged. Remaining narration is an estimated draft.
export const film = defineFilm({
  id: 'in-this-town-we-couldnt-make-a-sound',
  title: "In This Town, We Couldn't Make a Sound",
  pictureCheck: true,
  openingReview: true,
  look: 'hallway-night',
  post: { artStyle: 'classic-voxel' },
  audio: { src: 'audio/in-this-town-we-couldnt-make-a-sound/opening.wav' },
  audioCues: [{ at: 0, src: 'audio/in-this-town-we-couldnt-make-a-sound/opening-foley.wav' }],
  captions: { words: timing.words, y: .74, motion: 'on-beat', highlightWords: ['WARDEN','SOUND','SPOON'] },
  World,
  scenes: [scene1],
});
