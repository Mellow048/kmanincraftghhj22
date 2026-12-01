import { cam, storyScene } from "../../engine";
import { timing, pair, edge, path, drift, below, big, little, full, other, boot, lilboot, item, bell, prints } from "./kit";

export const scene4 = storyScene(timing, {
  id: "scene4",
  title: "The first bell",
  shots: [
    {
      cue: "4.climb", zone: "ravine", grade: "vibrant-day",
      note: "His hand reaches for the edge, gets close, and loses purchase.", subjects: [big],
      ...cam.push({on:[-.59,.36,.19], dist:3.5, to:3.25, yaw:-14, pitch:27, fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:[-.53,-1.08,.18],to:below,anim:'reachUp',face:'ouch'}}),
    },
    {
      cue: "4.sink", zone: "ravine", grade: "vibrant-day",
      note: "Look down into the pocket of powder as he sinks back into it.", subjects: [big],
      ...cam.push({on:[-.60,.03,.17], dist:3.1, to:2.78, yaw:30, pitch:23, fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:[-.53,-.94,.18],to:below,anim:'ache',face:'frown'}}),
    },
    {
      cue: "4.bell", zone: "bell", grade: "vibrant-day",
      note: "Cut away to the brass bell ringing so the deadline is visible.", subjects: [bell],
      ...cam.push({on:[65,1.26,.41], dist:2.9, to:2.65, yaw:-9, pitch:5, fov:43}),
      stage: pair({ringing:true}),
    },
    {
      cue: "4.go", zone: "ravine", grade: "vibrant-day",
      note: "His wave sends her toward school while he remains in the hole.", subjects: [big,little],
      ...cam.push({on:[.17,.45,.07], dist:4.55, to:4.20, yaw:8, pitch:21, fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:below,anim:'wave',face:'uneasy',look:drift},s:{from:drift,anim:'peek',face:'uneasy',look:edge}}),
    },
    {
      cue: "4.steps", zone: "ravine", grade: "vibrant-day",
      note: "From the school side, two reluctant steps carry her away from the hole.", subjects: [other],
      ...cam.push({on:[.84,.68,-.79], dist:4.4, to:4.04, yaw:155, pitch:14, fov:46}),
      stage: pair({powder:true,powderOff:true,s:{from:drift,to:[.85,0,-1.39],anim:'walk',angle:3.11,look:edge,face:'uneasy'}}),
    },
    {
      cue: "4.turn", zone: "ravine", grade: "vibrant-day",
      note: "Her turn toward him is the decision, not a spoken explanation.", subjects: [little],
      ...cam.push({on:[.74,.88,-.95], dist:3.45, to:3.20, yaw:7, pitch:7, fov:46}),
      stage: pair({powder:true,powderOff:true,s:{from:[.85,0,-1.39],to:[.63,0,-.72],anim:'walk',angle:-.30,look:edge,face:'brave'}}),
    },
    {
      cue: "4.bag", zone: "ravine", grade: "vibrant-day",
      note: "Follow the bag as it lands on the solid stone beside her.", subjects: [item],
      ...cam.push({on:[-1.29,.55,-.20], dist:3.0, to:2.75, yaw:10, pitch:21, fov:43}),
      stage: pair({powder:true,powderOff:true,s:{from:[-1.26,.049,-.26],anim:'crouch',noBag:true},prop:'bag',propFrom:[-1.32,.60,.06],propTo:[-1.32,.24,.06]}),
    },
    {
      cue: "4.tool", zone: "ravine", grade: "vibrant-day",
      note: "The tiny shovel from the door finally fills the frame.", subjects: [item],
      ...cam.push({on:[-1.05,.79,.10], dist:2.7, to:2.45, yaw:-6, pitch:17, fov:43}),
      stage: pair({powder:true,powderOff:true,s:{from:[-1.23,.049,-.22],anim:'reach',noBag:true},prop:'shovel',propFrom:[-1.24,.30,.11],propTo:[-.94,.93,.12]}),
    },
    {
      cue: "4.happy", zone: "ravine", grade: "vibrant-day",
      note: "His face goes from resignation to relief at the sight of it.", subjects: [big],
      ...cam.push({on:[-.50,.15,.16], dist:2.75, to:2.50, yaw:36, pitch:29, fov:43}),
      stage: pair({powder:true,powderOff:true,b:{from:below,anim:'talk',face:'grin',look:[-1.1,.85,-.15]}}),
    },
  ],
});
