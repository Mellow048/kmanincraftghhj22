import { defineFilm } from '../../engine';
import { timing } from './kit';
import { World } from './world';
import { scene1 } from './scene1';
import { scene2 } from './scene2';
import { scene3 } from './scene3';
import { scene4 } from './scene4';
import { scene5 } from './scene5';
import { scene6 } from './scene6';

export const film = defineFilm({
  id: 'in-this-town-my-sister-walked-across-the-snow',
  title: 'In This Town, My Sister Walked Across the Snow. I Fell Through.',
  topic: 'in-this-town',
  cut: 'short',
  pictureCheck: true,
  openingReview: true,
  look: 'overworld-day',
  post: { artStyle: "classic-voxel" },
  audio: { src: 'audio/in-this-town-my-sister-walked-across-the-snow/mix.mp3' },
  captions: { words: timing.words, y: .72, motion: 'on-beat', highlightWords: ['SNOW','LEATHER','BOOTS'], dangerWords: ['DOWN','SINKING'] },
  World,
  scenes: [scene1, scene2, scene3, scene4, scene5, scene6],
});
