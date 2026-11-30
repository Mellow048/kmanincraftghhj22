import {defineFilm} from '../../engine';
import {World} from './world';
import {scene1,timing} from './scene1';
export {timing};
export const film=defineFilm({
 id:"the-player-who-threw-gold-at-everything",
 title:"The Player Who Threw Gold at Everything",
 topic:"server-lore",
 pictureCheck:true,maxShotSeconds:3,post:{shaders:{preset:'vibrant-day',bloom:.035,diffusion:0,veil:0,shafts:0}},
 audio:{src:"audio/the-player-who-threw-gold-at-everything/mix.mp3"},
 captions:{words:timing.words,y:.75,motion:'on-beat',highlightWords:["GOLD","RUN","PIGLIN","BOOTS"]},
 World,scenes:[scene1],
});
