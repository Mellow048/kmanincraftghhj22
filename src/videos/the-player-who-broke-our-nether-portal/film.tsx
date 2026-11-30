import {defineFilm} from '../../engine';
import {World} from './world';
import {scene1,timing} from './scene1';
export {timing};
export const film=defineFilm({
 id:"the-player-who-broke-our-nether-portal",
 title:"The Player Who Broke Our Nether Portal",
 topic:"server-lore",
 pictureCheck:true,maxShotSeconds:3,post:{shaders:{preset:'vibrant-day',bloom:.035,diffusion:0,veil:0,shafts:0}},
 audio:{src:"audio/the-player-who-broke-our-nether-portal/mix.mp3"},
 captions:{words:timing.words,y:.75,motion:'on-beat',highlightWords:["PORTAL","DROP","LAVA","PATH"]},
 World,scenes:[scene1],
});
