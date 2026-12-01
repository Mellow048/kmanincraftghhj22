import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene3 = storyScene(timing, {
  id: "scene3",
  title: "The shortcut",
  shots: [
    {
      cue: "3.bridge", zone: "ravine", grade: "vibrant-day",
      note: "Let the stone crossing and school sit on the same clear screen axis, with the camera just across the crossing.", subjects: [full,other],
      ...cam.push({on:[-1.35,.76,.73], dist:4.2, to:3.95, yaw:163, pitch:18, fov:46}),
      stage: pair({powder:true,b:{from:[-1.56,.049,1.20],to:[-1.55,.049,.20],angle:3.10,anim:'walk'},s:{from:[-1.37,.049,1.85],to:[-1.34,.049,.81],angle:3.10,anim:'walk'}}),
    },
    {
      cue: "3.ask", zone: "ravine", grade: "vibrant-day",
      note: "Cut to her face as she asks him to come all the way inside.", subjects: [little],
      ...cam.push({on:[-1.40,.86,.85], dist:3.0, to:2.75, yaw:24, pitch:9, fov:43}),
      stage: pair({powder:true,s:{from:[-1.48,.049,.70],anim:'talk',face:'uneasy',look:[-1.53,1.1,.12]}}),
    },
    {
      cue: "3.sure", zone: "ravine", grade: "vibrant-day",
      note: "His quick yes is confident, almost a boast, before the shortcut.", subjects: [big],
      ...cam.push({on:[-1.34,1.16,.18], dist:2.7, to:2.45, yaw:-12, pitch:5, fov:43}),
      stage: pair({powder:true,b:{from:[-1.48,.049,.18],anim:'talk',face:'brave'}}),
    },
    {
      cue: "3.shortcut", zone: "ravine", grade: "vibrant-day",
      note: "The point takes the eye off the stone and onto untouched snow.", subjects: [big],
      ...cam.push({on:[-1.27,.91,.13], dist:3.4, to:3.02, yaw:-25, pitch:11, fov:46}),
      stage: pair({powder:true,b:{from:[-1.43,.049,.10],anim:'point',look:[.86,.1,-.20]}}),
    },
    {
      cue: "3.step", zone: "ravine", grade: "vibrant-day",
      note: "Track the contact of a brown boot leaving stone and landing on snow.", subjects: [lilboot],
      ...cam.push({on:[-.31,.52,.24], dist:4.75, to:4.40, yaw:13, pitch:28, fov:46}),
      stage: pair({powder:true,s:{from:[-1.04,0,.31],to:[.37,0,.10],anim:'walk',angle:1.7}}),
    },
    {
      cue: "3.held", zone: "ravine", grade: "vibrant-day",
      note: "Her next step lands without sinking; show her boots supporting her.", subjects: [other],
      ...cam.push({on:[.63,.52,.03], dist:3.0, to:2.75, yaw:10, pitch:18, fov:43}),
      stage: pair({powder:true,s:{from:[.39,0,.06],to:drift,anim:'walk',angle:1.54,face:'smile'}}),
    },
    {
      cue: "3.copy", zone: "ravine", grade: "vibrant-day",
      note: "Match the walking angle, then substitute the heavy silver boot.", subjects: [boot],
      ...cam.push({on:[-1.02,.34,.24], dist:3.3, to:3.05, yaw:-33, pitch:26, fov:46}),
      stage: pair({powder:true,b:{from:path,to:[-.63,0,.19],anim:'walk',angle:1.44}}),
    },
    {
      cue: "3.fell", zone: "ravine", grade: "vibrant-day",
      note: "A clear snow burst marks the instant he loses his footing.", subjects: [big],
      ...cam.push({on:[-.53,.56,.20], dist:3.3, to:3.05, yaw:3, pitch:26, fov:46}),
      stage: pair({powder:true,puff:true,b:{from:edge,to:below,progress:'drop',anim:'fall',face:'fear'}}),
    },
    {
      cue: "3.down", zone: "ravine", grade: "vibrant-day",
      note: "Hold close enough to read his embarrassed face at surface level.", subjects: [big],
      ...cam.push({on:[-.51,.16,.21], dist:2.65, to:2.40, yaw:-29, pitch:23, fov:43}),
      stage: pair({powder:true,powderOff:true,b:{from:below,anim:'talk',face:'uneasy'}}),
    },
  ],
});
