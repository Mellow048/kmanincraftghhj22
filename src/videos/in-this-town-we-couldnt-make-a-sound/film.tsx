import { defineFilm } from '../../engine';
import { timing } from './staging';
import { World } from './world';
import { scene1 } from './scene1';
import { scene2 } from './scene2';
import { scene3 } from './scene3';
import { scene4 } from './scene4';
import { scene5 } from './scene5';
import { scene6 } from './scene6';

export const film = defineFilm({
  id: 'in-this-town-we-couldnt-make-a-sound',
  title: "In This Town, We Couldn't Make a Sound",
  topic: 'in-this-town',
  pictureCheck: 'declared',
  // The owner requested the full cloud render in place of another opening preview.
  look: 'ward-night',
  post: { artStyle: 'classic-voxel' },
  audio: { src: 'audio/in-this-town-we-couldnt-make-a-sound/mix.mp3' },
  captions: { words: timing.words, y: .77, motion:'on-beat', highlightWords:['WARDEN','SOUND','MUSIC','TURN'], dangerWords:['HOLE','FELL'] },
  World,
  scenes: [scene1, scene2, scene3, scene4, scene5, scene6],
});
