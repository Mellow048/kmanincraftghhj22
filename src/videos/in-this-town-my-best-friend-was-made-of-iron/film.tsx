import { defineFilm } from '../../engine';
import { scene1, timing } from './scene1';
import { World } from './world';
export const film=defineFilm({
  id:'in-this-town-my-best-friend-was-made-of-iron',title:'In This Town, My Best Friend Was Made of Iron',
  topic: "in-this-town",
  cut: "short",
  pictureCheck:true,post:{shaders:{preset:'vibrant-day',bloom:.08,diffusion:.012,veil:0,shafts:0}},World,scenes:[scene1],look:'overworld-day',
  audio:{src:'audio/in-this-town-my-best-friend-was-made-of-iron/mix.mp3'},
  captions:{words:timing.words,y:.75,motion:'on-beat'},
});
