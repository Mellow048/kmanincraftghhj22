import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene5 = storyScene(timing, {
  id: "scene5",
  title: "Back above the snow",
  shots: [
    {
      cue: "5.dig", zone: "ravine", grade: "vibrant-day",
      note: "See her shovel cut a shallow foothold into the side near the path.", subjects: [little],
      ...cam.push({on:[-.86,.61,.09], dist:3.8, to:3.55, yaw:11, pitch:25, fov:46}),
      stage: pair({powder:true,powderOff:true,dugStep:true,s:{from:[-1.05,.049,-.03],to:[-.96,.049,.06],anim:'crouch',angle:1.05,prop:'shovel',noBag:true,face:'brave'}}),
    },
    {
      cue: "5.out", zone: "ravine", grade: "vibrant-day",
      note: "Follow his head and shoulders rising over the same stone edge.", subjects: [big],
      ...cam.push({on:[-.97,.61,.17], dist:4.1, to:3.67, yaw:11, pitch:22, fov:46}),
      stage: pair({powder:true,powderOff:true,dugStep:true,b:{from:below,to:[-1.37,.049,.24],progress:'lift',anim:'reachUp',face:'brave'}}),
    },
    {
      cue: "5.bag", zone: "ravine", grade: "vibrant-day",
      note: "She rummages for the thing she packed despite his joke.", subjects: [little],
      ...cam.push({on:[-1.42,.66,.08], dist:2.9, to:2.65, yaw:-37, pitch:22, fov:43}),
      stage: pair({powder:true,powderOff:true,s:{from:[-1.38,.049,-.18],anim:'crouch',noBag:true},prop:'bag',propFrom:[-1.37,.24,.09]}),
    },
    {
      cue: "5.lap", zone: "ravine", grade: "vibrant-day",
      note: "Return to exactly the brown leather pair at the centre of their exchange.", subjects: [item],
      ...cam.push({on:[-1.16,.66,.67], dist:3.0, to:2.68, yaw:24, pitch:22, fov:43}),
      stage: pair({powder:true,b:{from:[-1.30,.05,.29],anim:'sit',face:'wow'},prop:'boots',propFrom:[-1.02,1.02,.68],propTo:[-1.32,.41,.67]}),
    },
    {
      cue: "5.wear", zone: "ravine", grade: "vibrant-day",
      note: "Show brown leather on his feet instead of the original iron armor.", subjects: [boot],
      ...cam.push({on:[-1.27,.38,.31], dist:2.65, to:2.40, yaw:-29, pitch:21, fov:43}),
      stage: pair({powder:true,b:{from:[-1.34,.05,.29],to:[-1.29,.05,.32],anim:'standUp',leather:true}}),
    },
    {
      cue: "5.same", zone: "ravine", grade: "vibrant-day",
      note: "Repeat the earlier boot insert with the matching step and different leather sole.", subjects: [boot],
      ...cam.push({on:[-.88,.27,.23], dist:3.25, to:3.00, yaw:1, pitch:20, fov:46}),
      stage: pair({powder:true,b:{from:[-1.16,.049,.24],to:[-.62,0,.19],anim:'walk',angle:1.5,leather:true}}),
    },
    {
      cue: "5.stay", zone: "ravine", grade: "vibrant-day",
      note: "Keep feet and face in one shot so the audience sees him stay on top.", subjects: [full],
      ...cam.push({on:[-.28,.68,.16], dist:3.4, to:3.15, yaw:11, pitch:12, fov:46}),
      stage: pair({powder:true,b:{from:[-.48,0,.18],to:[-.03,0,.16],anim:'walk',angle:1.14,leather:true,face:'wow'}}),
    },
    {
      cue: "5.said", zone: "ravine", grade: "vibrant-day",
      note: "Her small smile is the answer instead of a scolding.", subjects: [little],
      ...cam.push({on:[.79,.91,-.10], dist:2.8, to:2.55, yaw:36, pitch:8, fov:43}),
      stage: pair({powder:true,s:{from:[.79,0,-.10],anim:'laugh',look:[0,.91,.17],face:'smile'}}),
    },
    {
      cue: "5.hand", zone: "ravine", grade: "vibrant-day",
      note: "She closes the gap and offers a hand while he is still surprised.", subjects: [big,little],
      ...cam.push({on:[.30,.77,.10], dist:4.0, to:3.75, yaw:-12, pitch:10, fov:46}),
      stage: pair({powder:true,b:{from:[-.18,0,.15],anim:'peek',look:[.49,.77,0],leather:true},s:{from:[.49,0,-.04],anim:'reach',angle:-.48,look:[-.18,.95,.15]}}),
    },
  ],
});
