import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene6 = storyScene(timing, {
  id: "scene6",
  title: "Who walked whom",
  shots: [
    {
      cue: "6.late", zone: "classroom", grade: "warm-sunset",
      note: "The two siblings approach a warmly lit classroom already in session; follow them from behind.", subjects: [full,other],
      ...cam.push({on:[94.99,.90,-.44], dist:4.65, to:4.23, yaw:0, pitch:11, fov:46}),
      stage: pair({b:{from:[94.67,.02,.41],to:[94.70,.02,-.56],anim:'walk',angle:3.08,leather:true},s:{from:[95.32,.02,.03],to:[95.32,.02,-1.02],anim:'walk',angle:3.08,face:'uneasy'},footprints:true}),
    },
    {
      cue: "6.class", zone: "classroom", grade: "warm-sunset",
      note: "See the seated class beyond her as she pauses just inside.", subjects: [little],
      ...cam.push({on:[95,1.04,-3.57], dist:3.6, to:3.24, yaw:21, pitch:12, fov:46}),
      stage: pair({s:{from:[95.01,.02,-3.03],to:[95.01,.02,-3.16],anim:'creep',angle:3.14,face:'uneasy'},classKids:true}),
    },
    {
      cue: "6.letgo", zone: "classroom", grade: "warm-sunset",
      note: "His lowering hand is his attempt to leave her there alone.", subjects: [big],
      ...cam.push({on:[94.63,1.13,-.94], dist:2.72, to:2.47, yaw:-8, pitch:5, fov:43}),
      stage: pair({b:{from:[94.63,.02,-.94],anim:'shrug',leather:true,face:'uneasy',look:[95.18,.90,-1.20]}}),
    },
    {
      cue: "6.squeeze", zone: "classroom", grade: "warm-sunset",
      note: "She reaches back and leads through the door instead of letting him go.", subjects: [big,little],
      ...cam.push({on:[95.02,.91,-1.33], dist:4.55, to:4.30, yaw:3, pitch:10, fov:46}),
      stage: pair({b:{from:[94.70,.02,-.70],to:[94.70,.02,-2.0],anim:'walk',angle:3.10,leather:true},s:{from:[95.25,.02,-1.13],to:[95.25,.02,-2.37],anim:'walk',angle:3.13,face:'grin'},footprints:true}),
    },
    {
      cue: "6.prints", zone: "classroom", grade: "warm-sunset",
      note: "The insert replaces the old silver steps with two sets of leather prints.", subjects: [prints],
      ...cam.push({on:[95,.08,-.35], dist:3.9, to:3.65, yaw:1, pitch:69, fov:46}),
      stage: pair({footprints:true}),
    },
    {
      cue: "6.front", zone: "classroom", grade: "warm-sunset",
      note: "The smaller kid is unmistakably in front in the final moving two-shot, facing the school door.", subjects: [big,little],
      ...cam.push({on:[95.0,.80,-1.19], dist:4.15, to:3.80, yaw:167, pitch:14, fov:46}),
      stage: pair({b:{from:[94.65,.02,-.39],to:[94.69,.02,-1.45],anim:'walk',angle:3.1,leather:true},s:{from:[95.30,.02,-.78],to:[95.27,.02,-1.86],anim:'walk',angle:3.1},footprints:true}),
    },
    {
      cue: "6.sub", zone: "classroom", grade: "warm-sunset",
      note: "End on her grinning at him after they cross the threshold together.", subjects: [big,little],
      ...cam.push({on:[95.03,.86,-2.36], dist:4.25, to:4.00, yaw:3, pitch:7, fov:46}),
      stage: pair({b:{from:[94.72,.02,-2.21],anim:'laugh',leather:true,look:[95.29,.9,-2.32]},s:{from:[95.29,.02,-2.44],anim:'laugh',look:[94.72,1.09,-2.21]},classKids:true}),
    },
  ],
});
