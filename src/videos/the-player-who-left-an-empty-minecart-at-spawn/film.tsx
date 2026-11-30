import {defineFilm} from '../../engine';
import {World} from './world';
import {scene1,timing} from './scene1';
export {timing};
export const film=defineFilm({
 id:"the-player-who-left-an-empty-minecart-at-spawn",
 title:"The Player Who Left an Empty Minecart at Spawn",
 topic:"server-lore",
 pictureCheck:true,maxShotSeconds:3,post:{shaders:{preset:'vibrant-day',bloom:.035,diffusion:0,veil:0,shafts:0}},
 audio:{src:"audio/the-player-who-left-an-empty-minecart-at-spawn/mix.mp3"},
 captions:{words:timing.words,y:.75,motion:'on-beat',highlightWords:["MINECART","RAILS","SPAWN","EMPTY"]},
 World,scenes:[scene1],
});
