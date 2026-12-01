import type { Timing, Vec3 } from '../../engine';
import clock from './timing.json';
export const timing = clock as Timing;
export const cue = (id:string)=>timing.cues.find(c=>c.id===id)!.start;
export const at = (id:string)=>cue(id)-cue(timing.cues.find(c=>c.id.split('.')[0]===id.split('.')[0])!.id);
export const angle=(a:Vec3,b:Vec3)=>Math.atan2(b[0]-a[0],b[2]-a[2]);
export const waist=(a:Vec3,y=1.25):Vec3=>[a[0],a[1]+y,a[2]];

// Shared across the cut, the audiovisual events each have exactly one time.
export const hit={
  catch:.31, market:at('1.move')+.43, tap1:at('1.tap')+.69,
  slot:at('2.slide')+1.64, song:at('2.slide')+1.73,
  heel:at('3.heel')+2.94, ear:at('3.other')+.28,
  stop:at('4.stop')+.73,
  leap:.32, grip:1.23, chip:at('5.fall')+1.34,
  knock:[at('5.knock')+.91,at('5.pattern')+.22,at('5.pattern')+1.24],
  break:at('5.turn')+1.48, grab:at('5.catch')+.61,
  reply:.94, answer:at('6.tap')+.70,
  replay:at('6.end')+1.72,
};
