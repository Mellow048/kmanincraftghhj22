import { cam, storyScene } from "../../engine";
import { timing, pair, edge, drift, below, big, little, lilboot } from "./kit";

// The cold open shows the fall once. The later "That morning" scene gives its cause.
export const scene1 = storyScene(timing, {
  id: "scene1",
  title: "The snow gives way",
  shots: [
    {
      cue: "1.hook", zone: "ravine",
      note: "Hold both siblings and the edge in one fixed frame: his foot gives way while hers stays above the snow.", subjects: [big,little],
      ...cam.push({on:[.13,.56,.05],dist:4.52,to:4.52,yaw:5,pitch:24,fov:46}),
      locked: true,
      stage: pair({powder:true,puff:true,b:{from:edge,to:below,progress:'drop',seconds:.33,anim:'fall',after:'reachUp',face:'fear'},s:{from:drift,anim:'peek',look:edge,face:'wow'}}),
    },
    {
      cue: "1.hook",
      cut: .70,
      zone: "ravine",
      note: "Cut on landing to her reaction. The shovel in her bag is the first clue that she might be able to help.", subjects: [little],
      ...cam.push({on:[.75,.87,-.14],dist:2.93,to:2.47,yaw:28,pitch:9,fov:43}),
      stage: pair({powder:true,powderOff:true,s:{from:drift,packed:true,to:[.59,0,-.06],seconds:.35,anim:'creep',after:'peek',look:edge,face:'wow',angle:-.59}}),
    },
    {
      cue: "1.school", zone: "ravine",
      note: "Her shoulders dip toward the hole. Keep the square backpack readable against the snowy school beyond.", subjects: [little],
      ...cam.truck({on:[.64,.85,-.13],by:[-.25,0,0],dist:3.15,yaw:39,pitch:12,fov:45}),
      stage: pair({powder:true,powderOff:true,s:{from:[.59,0,-.06],packed:true,anim:'crouch',look:[-.53,.28,.18],face:'uneasy',angle:-.51}}),
    },
    {
      cue: "1.cross", zone: "ravine",
      note: "Low insert: a leather sole lands, and the snow doesn't give. Let the boot, not the lens, move into the shot.", subjects: [lilboot],
      ...cam.push({on:[.50,.27,.07],dist:2.85,to:2.85,yaw:-20,pitch:19,fov:43}),
      locked: true,
      stage: pair({powder:true,powderOff:true,s:{from:[.59,0,-.06],to:[.25,0,.18],seconds:.36,anim:'walk',angle:-.96}}),
    },
    {
      cue: "1.drop", zone: "ravine",
      note: "No second fall: cut to his eyes and hand coming back above the rim for the punch line.", subjects: [big],
      ...cam.push({on:[-.51,.12,.18],dist:2.95,to:2.95,yaw:9,pitch:25,fov:44}),
      locked: true,
      stage: pair({powder:true,powderOff:true,b:{from:[-.53,-1.30,.18],to:below,seconds:.21,anim:'reachUp',face:'wow'}}),
    },
    {
      cue: "1.close", zone: "ravine",
      note: "Stay in the present as she crouches at the rim. His frantic beckon reverses the earlier promise without a replay.", subjects: [big,little],
      ...cam.truck({on:[.06,.41,.10],by:[-.30,0,0],dist:4.35,yaw:8,pitch:22,fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:below,anim:'reachUp',face:'uneasy',look:[.25,.85,.18]},s:{from:[.25,0,.18],anim:'crouch',look:edge,face:'uneasy',angle:-.57}}),
    },
    {
      cue: "1.chin", zone: "ravine",
      note: "An oblique close-up reveals just how deep he's stuck: his chin is level with the edge while his sister stays upright.", subjects: [big],
      ...cam.push({on:[-.36,.07,.20],dist:3.06,to:2.53,yaw:35,pitch:27,fov:46}),
      stage: pair({powder:true,powderOff:true,b:{from:[-.53,-1.22,.18],to:below,seconds:.28,anim:'ache',face:'ouch',look:[.25,.82,.18]},s:{from:[.25,0,.18],anim:'peek',look:edge,angle:-.57}}),
    },
  ],
});
