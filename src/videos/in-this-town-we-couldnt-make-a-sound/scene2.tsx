import { Block, cam, getPose, storyScene } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, boyFar, Chest, chestMark, Disc, Juke, Kid, kick, mix, Parcel, pop, recordMark, smooth, Walker, Warden } from './kit';
import { approach, chestSide, dropOff, homeSide, Loose, Signal } from './bridge';
import { at, hit, timing } from './staging';

function TownSide(t:number){
  const arrive=smooth(t,at('2.route'),1.62), point=smooth(t,at('2.promise'),.58), peek=smooth(t,at('2.glint')+.13,1.1), down=smooth(t,at('2.latch')+.10,.73);
  const a:Vec3=[1.25,.04,3.50], b:Vec3=approach;
  const parcel=mix(add(mix(a,b,arrive),[.25,.84,.01]),dropOff,down);
  return <>
    {Walker({a,b,t,seconds:1.62,look:mix([.36,2.32,1.92],chestMark,peek+.42*smooth(t,at("2.promise")+1.52,.72)*(1-peek)),face:peek>.5?'wow':'calm',motion:kick(t,at("2.glint")+2.66,1.32)})}
    <Parcel at={add(parcel,[0,.16*down,0])}/><Chest/><Loose/><Signal/>
    <Warden at={mix([.45,.04,3.58],homeSide,smooth(t,0,2.22))} yaw={2.78+.14*point} stride={smooth(t,0,2.22)*4.6} yawHead={-.49+.31*peek} crouch={.21+.34*point} bib="#b38a52"
      reach={[-.40-.23*point,1.22-.52*point,.47+.38*point]}/>
    <Block position={add(chestMark,[.15,.456,.346])} size={[.074,.05,.02]} color="#a5eb70" emissive="#9fe256" emissiveIntensity={.30+.9*kick(t,at('2.glint')+.84,.48)+.72*kick(t,at('2.glint')+3.93,.48)}/>
  </>;
}
function FarSide(t:number){
  const cross=at('2.cross'), lid=smooth(t,at('2.disc')+.10,.69), show=smooth(t,at('2.disc')+.63,.76),
    box=smooth(t,at('2.box')+.30,.87), place=smooth(t,at('2.place')+.30,.70),
    ready=smooth(t,at('2.slide')+.17,.66), insert=smooth(t,hit.slot-.35,.35);
  const p1=smooth(t,cross+.04,.31), p2=smooth(t,cross+.30,.87), p3=smooth(t,cross+1.10,.87), p4=smooth(t,cross+1.92,.87), foot=p2+p3+p4;
  const feet=mix(mix(mix(approach,[1.53,.04,-1.59],p2),[1.51,.04,-2.62],p3),chestSide,p4);
  feet[1]+=.15*kick(t,cross+.26,.85)+.09*kick(t,cross+1.15,.77)+.09*p1*(1-p2);
  const back=smooth(t,at('2.place')+.10,1.04), base=mix(feet,boyFar,back);
  const disc=mix(mix(add(chestMark,[0,.44,.12]),add(chestMark,[-.14,1.09,.48]),show),[.31,1.09,-2.77],box);
  const slot=add(recordMark,[0,.49,0]);
  const centre=mix(mix(disc,add(slot,[0,.34,.025]),ready),add(slot,[0,-.18,0]),insert);
  const juke=mix(mix(add(chestMark,[0,-.07,.08]),[.11,.73,-3.57],box),recordMark,place);
  juke[0]+=.12*kick(t,at("2.box")+1.8,1.53); juke[1]+=.063*kick(t,at("2.box")+1.82,1.46);
  return <>
    <Parcel at={add(dropOff,[0,.16,0])}/><Loose/><Signal/>
    <Chest open={lid*1.50}/>
    {Kid({at:base,t,yaw:2.84+.47*p4+.57*back,look:lid<.5?chestMark:back>.55?slot:centre,face:show>.5?'wow':'calm',
      anim:foot<2.99?'creep':'crouch',distance:foot<2.99?foot*1.34:undefined,
      pose:foot>=2.99?{...getPose(back>.05&&back<.9?'hold':'crouch',t),armR:[-.52-.79*show+.59*box-.65*ready,0,-.13],armL:[-.32-.94*box+.56*place-.45*kick(t,hit.song,1.06),0,.13+.23*kick(t,hit.song+.35,1.15)]}:undefined})}
    {lid>.3&&insert<.99&&<group key="disc" position={centre}><Disc tilt={-1.08*(1-show)+.26*box+.90*ready-.84*insert} spin={.40*show+.70*ready}/></group>}
    {box>.08&&<Juke at={juke} t={t-hit.song} play={t>=hit.song}/>}
  </>;
}
export const scene2=storyScene(timing,{
  id:'scene2',title:'The edge of the wool',shots:[
    {cue:'2.route',zone:'bridge',...cam.truck({on:[1.19,.97,3.0],by:[.22,.06,-1.55],dist:3.82,yaw:61,pitch:13,fov:44}),
      note:'Move at the courier’s pace while the parcel and changing stretches of carpet establish the route.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.promise',zone:'bridge',...cam.crane({on:[.77,1.72,2.23],onTo:[1.23,.55,.88],dist:4.08,toDist:3.68,yaw:-26,fromPitch:12,toPitch:36,fov:49}),
      note:'Behind the boy, follow Dad’s downward gesture all the way to the final piece of wool and the toes stopping on it.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.promise',
      cut:1.66,zone:'bridge',...cam.pan({from:[2.31,1.83,1.40],on:[1.40,.22,.53],onTo:[.31,.54,-3.90],fov:52}),
      note:'Boy’s POV: start at the last intact stepping stones, then see the opposite bank past the hole.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.glint',zone:'bridge',...cam.orbit({on:[1.51,1.42,1.09],dist:2.52,distTo:2.16,yaw:157,yawTo:147,pitch:8,fov:38}),
      note:'Reverse back into his face. His gaze lifts, then he leans forward rather than pointing at a distant dot.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.glint',
      cut:2.34,zone:'bridge',...cam.push({on:[-.15,.47,-4.14],dist:2.46,to:1.65,yaw:18,pitch:13,fov:36}),stillReason:'camera-reveal',
      note:'Keep the green sliver glued to its chest latch; the push brings the crooked lid and the reflected green into view.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.latch',zone:'bridge',...cam.crane({on:[1.68,.74,1.03],onTo:[1.74,.31,.90],dist:2.03,toDist:1.78,yaw:19,fromPitch:14,toPitch:30,fov:42}),
      note:'Track the parcel down and leave it behind on the near bank. The kid steps out of the parcel composition.',stage:(_,{sceneTime})=>TownSide(sceneTime)},
    {cue:'2.cross',zone:'bridge',...cam.truck({on:[1.52,.56,.63],by:[0,0,-2.40],dist:3.62,yaw:72,pitch:38,fov:48}),
      note:'Slice along the safe stepping stones so the footfalls keep the gap in the picture, not behind camera.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.disc',zone:'bridge',...cam.crane({on:[-.14,.49,-4.03],onTo:[-.27,.94,-3.82],dist:2.36,toDist:1.93,yaw:114,fromPitch:29,toPitch:11,fov:40}),
      note:'Rise with the lid and disc. The gold rim light catches the round shape clear of the dark interior.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.box',zone:'bridge',...cam.orbit({on:[.12,.74,-3.68],dist:2.54,distTo:2.16,yaw:80,yawTo:54,pitch:25,fov:44}),
      note:'Look into the box as the lower object rises. The child turns the slot into the light with both hands.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.box',
      cut:1.76,zone:'bridge',...cam.truck({on:[.05,.87,-3.55],by:[.28,-.32,.43],dist:2.52,yaw:99,pitch:28,fov:41}),
      note:'Follow the object across the child’s body and catch the green label briefly lined up with the slot.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.place',zone:'bridge',...cam.crane({on:[.33,.73,-3.39],onTo:[.52,.32,-3.10],dist:2.58,toDist:2.03,yaw:99,fromPitch:18,toPitch:29,fov:42}),
      note:'Let the block compress into the colored wool square, leaving the surrounding bare stone visible.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.slide',zone:'bridge',...cam.hold({on:[.52,.64,-3.04],dist:1.61,yaw:3,pitch:23,fov:35}),
      note:'Match cut the exact gap between disc and slot from behind his wrist, then leave the lens locked as the disc sinks.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
    {cue:'2.slide',
      cut:1.81,zone:'bridge',...cam.crane({on:[.52,.62,-3.06],onTo:[-.12,1.00,-2.77],dist:2.03,toDist:3.13,yaw:59,fromPitch:14,toPitch:6,fov:43}),
      note:'First song without talk: follow the first note up behind the box, then widen to show the child lifting his hands off the box.',stage:(_,{sceneTime})=>FarSide(sceneTime)},
  ],
});
