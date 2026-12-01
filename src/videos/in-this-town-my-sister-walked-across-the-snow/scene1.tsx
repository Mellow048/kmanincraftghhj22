import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The snow gives way",
  shots: [
    {
      cue: "1.hook", zone: "ravine", grade: "vibrant-day",
      note: "Start on the two siblings as his iron boot buckles and she looks back, already safe.", subjects: [big,little],
      ...cam.push({on:[.16,.68,.05], dist:4.65, to:4.33, yaw:7, pitch:21, fov:46}),
      stage: pair({powder:true,puff:true,b:{from:edge,to:[-.53,-.62,.18],progress:'drop',anim:'fall',face:'wow'},s:{from:drift,anim:'peek',look:edge}}),
    },
    {
      cue: "1.school", zone: "ravine", grade: "vibrant-day",
      note: "Her school bag and small uncertain glance say this walk matters to her.", subjects: [little],
      ...cam.push({on:[.83,.90,-.29], dist:3.05, to:2.80, yaw:36, pitch:8, fov:46}),
      stage: pair({powder:true,s:{from:drift,to:[.83,0,-.40],anim:'creep',face:'uneasy',look:edge}}),
    },
    {
      cue: "1.cross", zone: "ravine", grade: "vibrant-day",
      note: "Keep the leather soles and snow together as she finishes the crossing, from behind to feature her boots.", subjects: [other],
      ...cam.push({on:[.76,.54,.01], dist:3.35, to:3.10, yaw:-20, pitch:22, fov:46}),
      stage: pair({powder:true,s:{from:[.65,0,.38],to:[.86,0,-.26],anim:'walk',angle:2.81}}),
    },
    {
      cue: "1.drop", zone: "ravine", grade: "vibrant-day",
      note: "One uninterrupted plunge contrasts with the previous clean step.", subjects: [big],
      ...cam.push({on:[-.50,.72,.18], dist:3.6, to:3.35, yaw:6, pitch:24, fov:46}),
      stage: pair({powder:true,puff:true,b:{from:edge,to:below,progress:'drop',anim:'fall',face:'fear'}}),
    },
    {
      cue: "1.close", zone: "ravine", grade: "vibrant-day",
      note: "Brief replay: he waves her in close just before the collapse.", subjects: [big,little],
      ...cam.push({on:[.08,.76,.05], dist:4.35, to:4.10, yaw:-8, pitch:11, fov:46}),
      stage: pair({powder:true,b:{from:edge,anim:'wave',look:drift},s:{from:drift,anim:'peek',look:edge}}),
    },
    {
      cue: "1.chin", zone: "ravine", grade: "vibrant-day",
      note: "Only his block head and one hand are left at snow height.", subjects: [big],
      ...cam.push({on:[-.36,.07,.20], dist:3.06, to:2.81, yaw:35, pitch:27, fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:[-.53,-1.11,.18],to:below,anim:'reachUp',face:'ouch'}}),
    },
  ],
});
