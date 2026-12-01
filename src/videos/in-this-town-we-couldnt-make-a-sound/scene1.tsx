import { Block, cam, storyScene, getPose } from '../../engine';
import type { Vec3 } from '../../engine';
import { add, Cup, Kid, kick, mix, Parcel, pop, smooth, Spoon, Walker, Warden } from './kit';
import { at, hit, timing } from './staging';

const mat:Vec3=[-.28,.04,.78], dad:Vec3=[.48,.04,-.55], mum:Vec3=[.72,.04,-2.61];
const table:Vec3=[.32,.78,.29], bowl:Vec3=[.30,.99,.59], held:Vec3=[.10,.63,.59];
const stall:Vec3=[1.46,0,-1.53], vendor:Vec3=[-1.83,.04,-2.8];
const hand:Vec3=[-.19,.96,-3.11], tapOffsets=[0,.28,.84];
function SpoonAction(t:number,start:number,again=false){
  const age=t-start, fall=pop(age,0,hit.catch), returnIt=smooth(age,.49,1.07), retrieve=smooth(age,1.55,.50);
  const pos=mix(mix(bowl,held,fall),add(table,[-.10,.04,.19]),returnIt);
  const tip=.28-1.25*fall-.55*returnIt;
  const dadPalm=mix([-.64,1.11,.72],[-.38,.67,1.12],fall);
  return <>
    <Block position={add(table,[0,-.042,0])} size={[.78,.08,.61]} color="#82604e"/>
    <Block position={add(table,[.22,-.40,0])} size={[.13,.75,.31]} color="#645054"/>
    <Cup at={add(table,[.01,0,.13])}/>
    <group key="spoon" position={add(pos,[0,again?retrieve*.10:0,0])}><Spoon roll={tip}/></group>
    {Kid({at:add(mat,[-.20*kick(age,.16,.69),0,.08*kick(age,.15,.52)]),yaw:.54,t,look:pos,face:age>.14?'wow':'calm',
      pose:{...getPose('idle',t),armL:[-.92+.70*fall,0,.15],armR:[-1.05+.8*fall-.72*retrieve,0,-.13]}})}
    <Warden at={dad} reach={mix(dadPalm,[-.28,.98,1.13],returnIt)} yawHead={-.37+returnIt*.22} crouch={.39+kick(age,.04,.80)*.26} bib="#b38a52"/>
    {again&&<Warden at={mum} yaw={-.28} stride={1.4*t} scale={.80} bib="#b36553" coat="#514544"/>}
  </>;
}
function Market(t:number){
  const theta=hit.market-t;
  const turn=pop(t,hit.market,.21)-.88*smooth(t,hit.market+1.20,1.06);
  const lose=smooth(t,hit.market-.38,.38);
  const re=smooth(t,hit.market+.62,1.12);
  const n=smooth(t,at('1.dad')+.25,at('1.move')-at('1.dad')+1.1);
  return <>
    {Walker({a:[-1.00,.04,.30],b:[-.40,.04,-1.46],t,start:2.62,seconds:3.58,look:theta>0?mum:stall})}
    <Warden at={mum} yaw={.32+.73*turn} yawHead={.16+.24*turn} scale={.87} crouch={.32+.13*kick(t,hit.market-.4,.81)} bib="#b36553" coat="#514544"
      reach={[.39,1.04+.45*re,.82+.12*lose]} alert={turn} hear={-theta}/>
    <group key="parcel" position={mix(mix([1.28,1.05,-1.65],[1.58,.17,-1.20],lose),[1.18,1.07,-1.60],re)} rotation={[.7*lose*(1-re),.18,.47*lose*(1-re)]}><Parcel/></group>
    <Warden at={vendor} yaw={.80+.65*turn} yawHead={.23*turn} scale={.80} crouch={.42-.29*turn} trade={.49-.37*turn} bib="#67898c" alert={turn} hear={-theta-.10}/>
    <Warden at={mix([2.29,.04,-5.55],[-1.96,.04,-5.93],n)} yaw={-1.66+.73*turn} stride={n*16} scale={.91} bib="#69845f" alert={turn*.7} hear={-theta-.20}/>
    <Warden at={[-2.05,.04,-5.75-.34*n]} yaw={.51+.64*turn} yawHead={.25*turn} scale={.81} trade={.58+.18*Math.sin(3*t)} bib="#937599" hear={-theta-.25}/>
  </>;
}
function Farewell(t:number){
  const u=smooth(t,at('1.quiet')-.18,1.62), leave=smooth(t,at('1.pattern')+.78,1.52);
  const tap=tapOffsets.reduce((v,d)=>v+kick(t,hit.tap1+d,d>.8?.41:.18),0);
  const start:Vec3=[-.43,.04,-3.36], west:Vec3=[1.4,.04,-7.53];
  return <>
    {Walker({a:start,b:west,t,start:at('1.pattern')+.72,seconds:2.09,look:mix(hand,west,leave),carry:<Parcel/>,face:'smile'})}
    <group key="wrist" position={add(hand,[0,-.073*tap,0])}><Block position={[-.10,0,0]} size={[.29,.135,.158]} color="#e7ad83"/><Block position={[-.27,0,0]} size={[.19,.15,.165]} color="#cf8443"/></group>
    <Warden at={[.55,.04,-4.27]} yaw={-.14+.54*leave} yawHead={-.42+.73*leave} crouch={.35+.43*u-.35*leave} bib="#b38a52"
      reach={[-.50+.44*leave,.92+.22*leave-.13*tap,1.22]} stride={leave*.72}/>
  </>;
}
const spoon={key:'spoon',center:[0,.07,0] as Vec3,size:[.18,.37,.04] as Vec3};
export const scene1=storyScene(timing,{
  id:'scene1',title:'Every head turns',shots:[
    {cue:'1.rule',zone:'market',subjects:[spoon],focus:[{key:'spoon',minFill:[.16,.13],during:[0,.66]}],
      ...cam.hold({on:[.12,.87,.60],dist:1.73,yaw:8,pitch:8,fov:37}),
      note:'Start on the bright bowl and long handle already slipping. The massive Warden fingers intercept it at the bottom of picture.',stage:(_,{sceneTime})=>SpoonAction(sceneTime,0)},
    {cue:'1.rule',
      cut:.93,zone:'market',...cam.crane({on:[.08,.92,.33],onTo:[.13,1.29,-.12],dist:3.68,toDist:4.18,yaw:25,fromPitch:8,toPitch:14,fov:44}),
      note:'Rise from the catch to the child looking up and reveal Dad is the hand holding it.',stage:(_,{sceneTime})=>SpoonAction(sceneTime,0)},
    {cue:'1.dad',zone:'market',...cam.truck({on:[-.46,1.47,-1.74],by:[-.21,0,-1.01],dist:5.55,yaw:-68,pitch:20,fov:49}),
      note:'Follow the child into the wool street: two aprons, a handoff and a courier give the Wardens separate jobs.',stage:(_,{sceneTime})=>Market(sceneTime)},
    {cue:'1.dad',
      cut:2.04,zone:'market',...cam.orbit({on:[.23,1.38,-2.42],dist:5.10,distTo:4.67,yaw:-54,yawTo:-80,pitch:8,fov:46}),
      note:'Push through the traffic as Mum leans out with the parcel, leading the next accident.',stage:(_,{sceneTime})=>Market(sceneTime)},
    {cue:'1.move',zone:'market',...cam.whip({from:[2.00,2.26,1.61],on:[1.47,.65,-1.37],onTo:[.92,1.92,-2.48],fov:44,ease:'inOutSine'}),cameraWindow:[.43,1.04],
      note:'Stone impact pulls the lens up toward the horns; pass the eye line to the next Warden instead of waiting on the ground.',stage:(_,{sceneTime})=>Market(sceneTime)},
    {cue:'1.move',
      cut:1.16,zone:'market',...cam.hold({on:[-.66,1.69,-2.52],dist:5.04,yaw:2,pitch:6,fov:54}),
      note:'Vendor and Mum both home in before changing back into ordinary movement, even while the parcel is being retrieved.',stage:(_,{sceneTime})=>Market(sceneTime)},
    {cue:'1.catch',zone:'market',...cam.hold({on:[.04,.90,.67],dist:2.17,yaw:14,pitch:14,fov:38}),
      note:'Second angle makes the routine clear as Dad sets the spoon flat and the boy closes his hand over it.',stage:(_,{sceneTime})=>SpoonAction(sceneTime,at('1.catch')+.14,true)},
    {cue:'1.quiet',zone:'market',...cam.crane({on:[-.29,.38,-3.52],onTo:[-.15,1.22,-3.70],dist:3.55,toDist:4.08,yaw:10,fromPitch:22,toPitch:4,fov:41}),
      note:'Behind the parcel, wool cushions the step and Dad kneels to meet the courier before departure.',stage:(_,{sceneTime})=>Farewell(sceneTime)},
    {cue:'1.tap',zone:'market',...cam.hold({on:hand,dist:1.73,yaw:16,pitch:17,fov:33}),
      note:'The wrist from behind the sleeve fills the screen for the two quick taps and longer third tap; keep both hands visible.',stage:(_,{sceneTime})=>Farewell(sceneTime)},
    {cue:'1.pattern',zone:'market',...cam.truck({on:[.11,1.21,-3.96],by:[.78,.06,-2.03],dist:4.3,yaw:57,pitch:19,fov:48}),
      note:'Follow behind the boy from the wrist into the lane, with Dad lifting his head as the package leaves.',stage:(_,{sceneTime})=>Farewell(sceneTime)},
  ],
});
