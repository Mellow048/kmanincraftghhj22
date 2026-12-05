import React from "react";
import { Composition } from "remotion";
import { McPreview, McPreviewDefaults } from "./minecraft/McPreview";
import { McShort, McShortDefaults, mcShortMetadata } from "./minecraft/McShort";

// McPreview: one still of a staged set (npm run mc -- mc-preview <set>.voxel.json).
// McShort:   a whole short. base = the staged folder with plan.json + direction.json + voice.wav; its sets are the
//            sibling folders (public/mc-preview/<story>/<set>/world.json). Duration comes from plan.json.
// Add one <Composition> per story, like McDemo.
export const Root: React.FC = () => (
  <>
    <Composition id="McPreview" component={McPreview} durationInFrames={60} fps={30} width={1080} height={1920} defaultProps={{ ...McPreviewDefaults, dir: "mc-preview/demo/demo-yard", camera: "wide" }} />
    <Composition id="McDemo" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/demo/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownNobodyOpensTheRedDoor" component={McShort} durationInFrames={1605} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-nobody-opens-the-red-door/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownNobodyCanTouchMe" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-nobody-can-touch-me/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="ThePlayerWhoBoxedEveryoneIn" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/the-player-who-boxed-everyone-in/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownNobodyEverSeesMeLeave" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-nobody-ever-sees-me-leave/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InflationExplainedUsingMinecraft" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/inflation-explained-using-minecraft/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="ThePlayerWhoNeverAnswered" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/the-player-who-never-answered/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
  </>
);
