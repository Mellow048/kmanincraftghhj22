import {defineFilm} from '../../engine';
import {World} from './world';
import {scene1,timing} from './scene1';
export {timing};
export const film=defineFilm({
 id:"the-player-who-kept-stealing-our-boats",
 title:"The Player Who Kept Stealing Our Boats",
 topic:"server-lore",
 pictureCheck:true,maxShotSeconds:3,post:{shaders:{preset:'vibrant-day',bloom:.035,diffusion:0,veil:0,shafts:0}},
 audio:{src:"audio/the-player-who-kept-stealing-our-boats/mix.mp3"},
 captions:{words:timing.words,y:.75,motion:'on-beat',highlightWords:["BOATS","FARMER","EMPTY","BACK"]},
 World,scenes:[scene1],
});
