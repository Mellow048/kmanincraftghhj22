import { defineFilm } from '../../engine';
import { timing, scene1 } from './scene1';
import { World } from './world';

export const film=defineFilm({
  id:'in-this-town-my-mum-lived-under-the-bridge',title:'In This Town, My Mum Lived Under the Bridge',
  topic:'in-this-town',
  cut:'short',
  pictureCheck:true,World,scenes:[scene1],look:'overworld-night',
  post:{exposure:1.04,shaders:{preset:'lantern-story',bloom:.19,threshold:1.39,diffusion:.04,veil:.011,shafts:0,warmth:.37}},
  audio:{src:'audio/in-this-town-my-mum-lived-under-the-bridge/mix.mp3'},
  captions:{words:timing.words,y:.72,motion:'on-beat'},
});
