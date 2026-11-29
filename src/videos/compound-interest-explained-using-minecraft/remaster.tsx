import { Block, PixelText, SolidBox, Vox, blendPose, gaitPose, getPose, moveBetween, type ShotSubject, type StoryShot, type Vec3 } from '../../engine';
import { EliteLead, Felint } from './kit';
import { ColdOpenLettering } from './title';
import { aimHand, between, ease, grip, trayKneel } from '../../pilots/directing-proof/blocking';
import { Account, Emeralds, depositAction, left, right, mintChest, mintLead, mintOpeningShots, receiptSpot, seated } from '../../pilots/directing-proof/felint';

type Key = 'pair' | 'left' | 'right';
const empty: readonly number[] = [], first = [4], secondLeft = [4,4], leftFull = [4,4,4], secondRight = [4,5], rightFull = [4,5,6];
const balance = (r:readonly number[], selected:boolean) => 64+r.reduce((sum,_,i)=>sum+(selected?[16,20,25][i]:16),0);
const fromLocal = (a:Vec3,b:Vec3):Vec3 => a.map((v,i)=>v+b[i]) as Vec3;
const toReceipt = (i:number,isRight:boolean):Vec3 => fromLocal(isRight?right:left,receiptSpot(i,isRight));
const chute = (isRight:boolean):Vec3 => [isRight?right[0]+.43:left[0]-.43,.725,-.11];
const deposit = depositAction(true,1.107);

const low = { from:[.03,2.33,5.14] as Vec3,to:[.03,2.13,4.93] as Vec3,target:[0,.69,.06] as Vec3,fov:55 };
const overhead = {from:[.12,3.91,3.40] as Vec3,to:[-.04,3.54,3.29] as Vec3,target:[.06,.53,.02] as Vec3,fov:61};
const sideView = (side: number) => ({from:[side*1.80,2.5,3.08] as Vec3,to:[side*1.43,2.29,2.82] as Vec3,target:[side*.68,.65,.08] as Vec3,fov:50});
const defaultPair: NonNullable<StoryShot['subjects']> = [mintChest('left'),mintChest('right')];

function mint({ l=first, r=first, showRate=false, children }: {
  l?:readonly number[];r?:readonly number[];showRate?:boolean;children?:React.ReactNode;
}) {
  return <>
    <group key="left" position={left}><Account selected={false} pos={[0,0,0]} amount={balance(l,false)} rounds={l} plate="START" /></group>
    <group key="right" position={right}><Account selected pos={[0,0,0]} amount={balance(r,true)} rounds={r} plate="NOW" /></group>
    {[left,right].map((p,i)=><group key={i} position={seated(p)}><Emeralds /></group>)}
    {showRate && <group position={[.0,1.21,-.61]}>
      <Block size={[1.69,.66,.11]} color="#26344e" />
      <PixelText text="25%" position={[0,.103,.065]} height={.27} />
      <PixelText text="DEMO RATE" position={[0,-.198,.065]} height={.123} color="#ffd77c" />
    </group>}
    {children}
  </>;
}

// Cold open on the experiment's result, not the approach to the workbench.
const resultTitle:ShotSubject={key:'opening-title',center:[0,0,0],size:[2.77,.91,.14]};
const titleCamera={from:[.02,2.56,5.78] as Vec3,to:[.02,2.33,5.23] as Vec3,target:[.0,1.06,.02] as Vec3,fov:55};
function resultStage(t:number) {
  const settled=t>=.28;
  const rain=(rightSide:boolean)=>{
    const dest=toReceipt(2,rightSide);
    const k=ease(t,0,.28);
    const p=between([dest[0]+(rightSide?.23:-.20),1.02,dest[2]-.19],dest,k);
    return <group key={rightSide?'return-now':'return-start'} position={p} scale={.72} rotation={[0,(1-k)*.26,0]}><Emeralds count={rightSide?6:4}/></group>;
  };
  return mint({l:settled?leftFull:secondLeft,r:settled?rightFull:secondRight,children:<>
    <group key="opening-title" position={[0,1.83,-.57]}>
      <Block size={[2.85,.98,.124]} color="#273b52" />
      <Block size={[2.81,.04,.13]} position={[0,.458,0]} color="#d5ba79" />
      <Block size={[2.81,.04,.13]} position={[0,-.458,0]} color="#56bf90" />
      <ColdOpenLettering />
    </group>
    {!settled && <>{rain(false)}{rain(true)}</>}
  </>});
}
const opening:StoryShot={cue:'1.title',zone:'mint',...titleCamera,
  subjects:[resultTitle,...defaultPair],note:'The exact title is in frame from the first image. At the same time the emeralds fall into the two accounts.',stage:resultStage};


function paymentShot(cue:string, focus:Key, l:readonly number[], r:readonly number[], pulse:number, both=false, extra?:()=>React.ReactNode):StoryShot {
  const isRight = focus==='right';
  const views = focus==='pair' ? overhead : sideView(isRight?1:-1);
  return { cue, zone:'mint', ...views,
    subjects:[...(focus==='pair'?defaultPair:[mintChest(focus)]),{key:'payment',center:[0,.12,0],size:[.31,.32,.32],active:[.12,.58]}],
    note:'Follow the emeralds out of the hopper and into their own spot. The balance changes only on landing.',
    stage:(t,{dur})=>{
      const from=.10, landed=.62;
      const moving = (rightSide:boolean,p: number,i:number) => {
        const k=ease(t,from,landed);
        const pos=between(chute(rightSide),toReceipt(i,rightSide),k);
        if(t<landed) pos[1]+=.13*Math.sin(k*Math.PI);
        return <group key={rightSide===isRight?'payment':'other-payment'} position={pos} scale={.72}><Emeralds count={p} /></group>;
      };
      const after=t>=Math.min(landed,dur);
      return mint({l:after&&(both||!isRight)?[...l,pulse]:l,r:after&&(both||isRight)?[...r,pulse]:r,
        children:<>{extra?.()}{!after&&t>=from?<>{moving(isRight,pulse,isRight?r.length:l.length)}{both?moving(true,pulse,r.length):null}</>:null}</>});
    }};
}
// Hold the 80 → 96 → 112 readouts at the spoken numbers, with another
// matching amount falling into its actual slot before each dial changes.
function fixedBalance(): StoryShot {
  const firstLand=.98, lastLand=1.71;
  return {cue:'4.left112',zone:'mint',from:[-2.52,2.86,2.76],to:[-1.97,2.60,2.67],target:[-.68,.59,.05],fov:56,
    subjects:[mintChest('left')], note:'Track both identical sixteen-emerald payments as the left balance goes 80 to 96 to 112 on the words.',
    stage:t=>{
      const rounds=t<firstLand?first:t<lastLand?secondLeft:leftFull;
      const land=t<firstLand?firstLand:lastLand;
      const k=ease(t,land-.40,land);
      const point=between(chute(false),toReceipt(rounds.length,false),k);
      return mint({l:rounds,children:t>=land-.40&&t<land?<group key="payment" position={point} scale={.72}><Emeralds count={4} /></group>:null});
    },
  };
}

function compareShot(cue:string, focus:Key, l:readonly number[],r:readonly number[], note:string, high=false):StoryShot {
  return {cue,zone:'mint',...(focus==='pair'?(high?overhead:low):sideView(focus==='left'?-1:1)),
    subjects:focus==='pair'?defaultPair:[mintChest(focus)],stillReason:'camera-reveal',note,stage:()=>mint({l,r})};
}
// A slot-level insert looks across the rows rather than straight down the
// pair's axis. Use it for pile size; return to the straight-on angle for dials.
function slotView(cue:string, side:number, l:readonly number[], r:readonly number[]): StoryShot {
  const x=side*.66;
  return {...compareShot(cue,side<0?'left':'right',l,r,'Look across the payout slots with this account filling the frame.'),
    from:[x+side*1.95,2.73,1.49],to:[x+side*1.48,2.42,1.53],target:[x,.53,.10],fov:58};
}
const withdrawRoot:Vec3=[1.05,0,.72], yaw=-2.64;
const trayMark=toReceipt(0,true);
function withdrawing(t:number) {
  const dip=ease(t,.11,.62)*(1-ease(t,.74,1.49));
  const base=blendPose(getPose('idle',0),trayKneel(),dip);
  const target=between(trayMark,[1.12,.94,.48],ease(t,.67,1.31));
  const pose=aimHand(withdrawRoot,yaw,base,1,target,ease(t,.12,.55));
  return {pose,hand:grip(withdrawRoot,yaw,pose)};
}

const loose:Vec3=[1.17,.44,1.27];
const outside:ShotSubject={key:'withdraw-tray',center:[0,.48,0],size:[.40,.165,.36]};
const receiptReleased = 1.62;
const withdrawnAt = withdrawing(receiptReleased).hand;
function returnTray() {
  return <group key="withdraw-tray" position={[loose[0],0,loose[2]]}>
    <Vox kind="planks" position={[0,.19,0]} size={[.32,.38,.32]} tint="#946143" />
    <Block position={[0,.413,0]} size={[.39,.054,.35]} color="#b9824d" />
    <Block position={[0,.40,.179]} size={[.38,.064,.024]} color="#63534a" />
    <SolidBox name="withdrawal stand" position={[0,.22,0]} size={[.39,.44,.35]} />
  </group>;
}
function extraReceipts(position:Vec3) { return <group key="withdrawn" position={position} scale={.72}><Emeralds /></group>; }

function crossCheck(cue:string, isRight:boolean, l:readonly number[], r:readonly number[]): StoryShot {
  const sign=isRight?1:-1;
  const mark=isRight?right:left;
  const from:Vec3=[sign*2.12,0,-1.35], to:Vec3=[sign*1.50,0,-.97];
  const endYaw=-sign*.69;
  return {cue,zone:'mint',from:[sign*2.60,2.07,4.9],to:[sign*2.11,1.83,3.77],target:[sign*1.57,.87,-.26],targetTo:[sign*.96,.77,-.13],fov:60,
    subjects:[mintLead,mintChest(isRight?'right':'left')],note:isRight?'Felint crosses to NOW and looks down at the actual current earnings.':'Felint steps to START and checks that the mark is fixed at the original stack.',
    stage:t=>{
      const walk=moveBetween(from,to,t,-.1,1.18);
      const base=blendPose(getPose('idle',0),gaitPose('walk',walk.animDistance),ease(t,-.13,.18)*(1-ease(t,1.01,1.32)));
      return mint({l,r,children:<Felint key="felint" showNameTag={false} position={walk.position} rotationY={walk.rotationY+(endYaw-walk.rotationY)*ease(t,.97,1.37)} animation={walk.moving?'walk':'idle'} animDistance={walk.animDistance} pose={blendPose(base,getPose('leanOver',0),ease(t,1.33,2.08)*.66)} plantFeet breath={0} weightShift={0} lookAt={seated(mark)} face="calm" />});
    }};
}

function demoShot():StoryShot {
  return {cue:'2.demo',zone:'mint',from:[1.74,2.23,4.03],to:[1.39,1.92,3.11],target:[1.12,1.13,-.64],targetTo:[.36,1.08,-.51],fov:49,
    subjects:[{...mintLead,key:'sterling'}],note:'Sterling walks in with the rate card and seats it behind both trays on “demo rate”.',
    stage:t=>{
      const w=moveBetween([1.69,0,-1.48],[.53,0,-1.39],t,-.22,.72);
      const yaw=w.rotationY+(.09-w.rotationY)*ease(t,.53,.83);
      const pose=aimHand(w.position,yaw,blendPose(getPose('idle',0),gaitPose('walk',w.animDistance),1-ease(t,.53,.78)),1,[.31,1.18,-.73],.66);
      const contact=grip(w.position,yaw,pose);
      const k=ease(t,.82,1.18);
      const pos=between(contact,[0,1.21,-.61],k);
      return mint({l:empty,r:empty,children:<>
        <EliteLead key="sterling" position={w.position} rotationY={yaw} pose={pose} animation={w.moving?'walk':'idle'} animDistance={w.animDistance} breath={0} weightShift={0} plantFeet lookAt={pos} />
        <group position={pos}>
          <Block size={[1.05,.38,.08]} color="#26344e" />
          <PixelText text="DEMO RATE" position={[0,.021,.048]} height={.135} color="#ffd77c" />
        </group>
      </>});
    }};
}

export const remasteredShots: StoryShot[] = [
  opening,
  ...mintOpeningShots.filter((_,i)=>i!==3).map((shot,i)=>({...shot,cue:['1.equal','1.extra','1.why','2.deposit'][i]})),
  { ...low, cue:'2.same', zone:'mint',subjects:defaultPair,stillReason:'camera-reveal',note:'Let the reference balances settle on the same line before introducing the rate.', stage:()=>mint({l:empty,r:empty}) },
  {...low,from:[-.23,2.41,5.30],to:[.20,2.06,5.08],target:[0,.96,-.09],cue:'2.rate',zone:'mint',subjects:defaultPair,stillReason:'camera-reveal',note:'Tilt up from the matched balances to the quarter-rate placard.',stage:()=>mint({l:empty,r:empty,showRate:true})},
  demoShot(),
  paymentShot('3.first','pair',empty,empty,4,true),
  slotView('3.sixteen',-1,first,first),
  compareShot('3.eighty','pair',first,first,'Drop to the eye line of both balances at 80.'),
  {...compareShot('3.equal80','pair',first,first,'Look crosswise, with both equal first payments aligned in the overhead view.',true),from:[2.44,4.29,3.48],to:[1.94,4.04,3.25],target:[0,.46,.03],fov:58},
  crossCheck('4.start',false,first,first),
  slotView('4.flat',-1,first,first),
  fixedBalance(),
  slotView('4.stacks',-1,leftFull,first),
  crossCheck('5.now',true,leftFull,first),
  {cue:'5.retain',zone:'mint',...sideView(1),from:[2.02,2.54,3.84],to:[1.76,2.43,3.65],target:[.92,.79,.38],fov:55,subjects:[mintChest('right'),mintLead],
    note:'Felint reaches toward the first payment, considers taking it, then draws his hand back without touching it.',
    stage:(t)=>{const dip=ease(t,.08,.62)*(1-ease(t,1.06,1.74));
      const pose=aimHand(withdrawRoot,yaw,blendPose(getPose('idle',0),getPose('crouch',0),dip),1,trayMark,.72*dip);
      return <><Felint key="felint" showNameTag={false} position={withdrawRoot} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0} lookAt={trayMark} />{mint({l:leftFull,r:first})}</>;
    }},
  paymentShot('5.twenty','right',leftFull,first,5),
  slotView('5.right100',1,leftFull,secondRight),
  paymentShot('6.twentyfive','right',leftFull,secondRight,6),
  crossCheck('6.final',true,leftFull,rightFull),
  compareShot('6.compare','pair',leftFull,rightFull,'Use the same axis to compare 112 and 125.'),
  slotView('6.earned',1,leftFull,rightFull),
  {cue:'7.withdraw',zone:'mint',...sideView(1),from:[-1.49,3.11,2.61],to:[-1.53,2.94,3.18],target:[.76,.80,.36],targetTo:[.86,.76,.52],fov:61,subjects:[mintChest('right'),mintLead,{...outside,active:[1.61,2.3]}],
    note:'Run the alternate test: Felint physically pulls out the first payment. The count drops from 80 to 64 as the stack clears the tray.',
    stage:(t)=>{const {pose,hand}=withdrawing(t);
      const filmed = t<.66 ? trayMark : t<receiptReleased ? hand : between(withdrawnAt,loose,ease(t,receiptReleased,1.93));
      return <>
        <Felint key="felint" showNameTag={false} position={withdrawRoot} rotationY={yaw} pose={pose} plantFeet breath={0} weightShift={0} lookAt={filmed} />
        {mint({l:leftFull,r:t<.66?first:empty,children:<>{returnTray()}{t<.66?null:extraReceipts(filmed)}</>})}
      </>;
    }},
  { ...compareShot('7.reset','right',leftFull,empty,'Show the withdrawn stack beside, not inside, the account.'),target:[.91,.10,.50],fov:55,subjects:[mintChest('right'),outside],stage:()=>mint({l:leftFull,r:empty,children:<>{returnTray()}{extraReceipts(loose)}</>}) },
  {...paymentShot('7.same16','right',leftFull,empty,4,false,()=> <>{returnTray()}{extraReceipts(loose)}</>),target:[.89,.10,.40],fov:55,subjects:[mintChest('right'),outside]},
  { ...compareShot('7.explain','right',leftFull,first,'Frame the equal payments, one outside the balance and one inside.'),from:[2.82,3.13,2.23],to:[2.41,3.04,2.29],target:[.78,.08,.39],fov:58,subjects:[mintChest('right'),outside],stage:()=>mint({l:leftFull,r:first,children:<>{returnTray()}{extraReceipts(loose)}</>}) },
  { ...mintOpeningShots[4],cue:'8.restore',from:[-1.57,2.58,4.89],target:[1.09,.88,.70],note:'Set up the original deposit again; the right stack registers on contact.',stage:(t)=>{
      const a=deposit(t);
      return <>
        <Felint key="felint" showNameTag={false} position={a.pos} rotationY={a.yaw} pose={a.pose} animation={a.move.moving?'walk':'idle'} animDistance={a.move.animDistance} plantFeet breath={0} weightShift={0} lookAt={a.drop} />
        <group key="right" position={right}><Account selected pos={[0,0,0]} amount={a.arrived?64:0} /></group>
        <group key="left" position={left}><Account selected={false} pos={[0,0,0]} amount={64} /></group>
        <group key="deposit" position={a.drop}><Emeralds /></group>
        <group position={seated(left)}><Emeralds /></group>
      </>;
    }},
  compareShot('8.follow','pair',empty,empty,'Pull back to the starting pair before the loop.'),
  { ...opening,cue:'8.loop',from:[.54,2.78,6.30],to:opening.from,target:opening.target,targetTo:opening.target,
    stillReason:'camera-reveal', note:'Return to the opening title and the same poised emeralds, then match the exact first camera.',stage:()=>resultStage(0) },
];

// These inserts change the information in frame (rule, existing balance,
// or new receipt). They aren't speed ramps on a planted hand or a slow pan
// repeated from a slightly different angle.
const receiptCard = (text:string, side:-1|1) => <group position={[side*.66,1.03,-.58]}>
  <Block size={[1.30,.31,.09]} color={side<0?'#263966':'#164936'} />
  <PixelText text={text} position={[0,0,.052]} height={.19} maxWidth={1.19} color={side<0?'#b8d2ff':'#aaffcb'}/>
</group>;
export const emphasisTakes = new Map<string,StoryShot[]>([
  ['2.same',[{...slotView('2.same',1,empty,empty),cut:1.46,from:[1.86,2.81,2.90],to:[1.68,2.50,2.72],target:[.58,.64,.10],fov:55,
    note:'Check the same sixty-four in the second chest before the quarter rate appears.'}]],
  ['2.rate',[{...sideView(-1),cue:'2.rate',cut:1.1,zone:'mint',from:[-2.67,2.43,3.54],to:[-2.51,2.21,3.32],target:[-.39,1.04,-.33],
    subjects:[mintChest('left')], fov:58, stillReason:'camera-reveal',note:'Cut diagonally across the unchanged start stack to the printed 25% rule.',stage:()=>mint({l:empty,r:empty,showRate:true})}]],
  ['4.start',[{...slotView('4.start',-1,first,first),cut:1.35,from:[-1.81,1.84,2.47],to:[-1.62,1.62,2.11],target:[-.65,.62,.06],fov:59,
    note:'Freeze the reference at the original 64, not the 80 currently in the tray.',stage:()=>mint({children:receiptCard('BASE 64',-1)})}]],
  ['5.now',[{...slotView('5.now',1,leftFull,first),cut:1.24,from:[1.75,1.89,2.63],to:[1.68,1.67,2.29],target:[.65,.67,.02],fov:57,
    note:'Reverse the visual rule: the reference now includes that first payout.',stage:()=>mint({l:leftFull,children:receiptCard('BASE 80',1)})}]],
  ['5.twenty',[{...slotView('5.twenty',1,leftFull,secondRight),cut:1.44,from:[2.48,2.52,1.68],to:[2.25,2.26,1.62],target:[.65,.67,.02],fov:57,
    note:'Let the new twenty read above the two unequal rows; the emeralds are already seated.',stage:()=>mint({l:leftFull,r:secondRight,children:receiptCard('+20',1)})}]],
  ['6.final',[{...slotView('6.final',1,leftFull,rightFull),cut:1.17,from:[-1.26,3.04,2.56],to:[-.78,2.85,2.39],target:[.62,.51,.07],fov:53,
    note:'Reverse into the earned stacks: the final pile is larger than either earlier payment.',stage:()=>mint({l:leftFull,r:rightFull,children:receiptCard('+25',1)})}]],
]);
