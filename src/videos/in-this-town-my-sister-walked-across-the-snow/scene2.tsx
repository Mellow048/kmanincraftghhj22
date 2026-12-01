import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene2 = storyScene(timing, {
  id: "scene2",
  title: "The boots she packed",
  shots: [
    {
      cue: "2.door", zone: "home", grade: "vibrant-day",
      note: "Outside the lodge, she steps into his path holding something.", subjects: [full,other],
      ...cam.push({on:[35.12,.76,.57], dist:4.55, to:4.20, yaw:19, pitch:9, fov:46}),
      stage: pair({b:{from:[34.61,0,.61],to:[34.67,0,.65],anim:'creep'},s:{from:[35.62,0,.56],to:[35.32,0,.64],anim:'walk',angle:-1.1,prop:'boots',look:[34.52,1.0,.63]}}),
    },
    {
      cue: "2.gift", zone: "home", grade: "vibrant-day",
      note: "Isolate the dull brown spare boots as she offers them forward.", subjects: [item],
      ...cam.push({on:[35.05,.77,1.06], dist:3.25, to:2.90, yaw:-30, pitch:17, fov:43}),
      stage: pair({s:{from:[35.35,0,.63],anim:'reach'},prop:'boots',propFrom:[35.20,.66,.92],propTo:[34.98,.81,1.07]}),
    },
    {
      cue: "2.iron", zone: "home", grade: "vibrant-day",
      note: "Put the shiny iron armor in close as he lifts his toe.", subjects: [boot],
      ...cam.push({on:[34.61,.34,.70], dist:2.5, to:2.25, yaw:-15, pitch:16, fov:43}),
      stage: pair({b:{from:[34.61,.02,.66],to:[34.61,.15,.73],anim:'jump',face:'grin'}}),
    },
    {
      cue: "2.no", zone: "home", grade: "vibrant-day",
      note: "He shrugs the gift off, pleased with his supposedly real boots.", subjects: [big],
      ...cam.push({on:[34.68,1.10,.65], dist:2.6, to:2.35, yaw:12, pitch:4, fov:43}),
      stage: pair({b:{from:[34.68,0,.65],anim:'shrug',face:'grin',look:[35.26,.92,.66]}}),
    },
    {
      cue: "2.bag", zone: "home", grade: "vibrant-day",
      note: "See the spare pair go down into the school bag, not vanish on a cut.", subjects: [item],
      ...cam.push({on:[35.21,.66,1.02], dist:2.85, to:2.60, yaw:-12, pitch:22, fov:43}),
      stage: pair({s:{from:[35.21,0,.58],anim:'crouch',noBag:true},prop:'boots',propFrom:[35.21,.94,1.06],propTo:[35.21,.31,1.08]}),
    },
    {
      cue: "2.shovel", zone: "home", grade: "vibrant-day",
      note: "Plant the little blade sticking out beside the boots.", subjects: [item],
      ...cam.push({on:[35.25,.49,.96], dist:2.85, to:2.60, yaw:4, pitch:18, fov:43}),
      stage: pair({s:{from:[35.26,0,.58],anim:'crouch',noBag:true},prop:'shovel',propFrom:[35.25,.65,.97],propTo:[35.25,.44,.98]}),
    },
  ],
});
