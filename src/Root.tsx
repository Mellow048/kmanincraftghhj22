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
    <Composition id="WhyYourBrainForgetsWhenYouEnterARoom" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/why-your-brain-forgets-when-you-enter-a-room/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="WhyCantYouForceYourselfToPoop" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/why-cant-you-force-yourself-to-poop/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownExceptMe" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-except-me/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="WhyTheRarestOreIsWorthless" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/why-the-rarest-ore-is-worthless/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="NobodyCanBreakSpawn" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/nobody-can-break-spawn/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryPromiseTurnsYouToGlass" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-promise-turns-you-to-glass/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownUnderTheMountainIHidACatInMyHouse" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-under-the-mountain-i-hid-a-cat-in-my-house/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownIRanFromTheSun" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-i-ran-from-the-sun/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownOurOwnGolemStealsEveryNight" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-our-own-golem-steals-every-night/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryApologyGrowsAFlower" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-every-apology-grows-a-flower/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="TheOneBlockBridge" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/the-one-block-bridge/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownTheGateOnlyOpensForPeopleWhoAreExpected" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-the-gate-only-opens-for-people-who-are-expected/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownALanternOnlyBurnsForTheTruth" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-a-lantern-only-burns-for-the-truth/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownIAmTheOnlySkeletonInAWolfVillage" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-i-am-the-only-skeleton-in-a-wolf-village/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownSkeletonAndChainedDog" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-skeleton-and-chained-dog/short", tail: 75 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownTheBellOnlyRingsForSomeoneComingHome" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-the-bell-only-rings-for-someone-coming-home/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownEveryoneGetsAProtector" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-everyone-gets-a-protector/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
    <Composition id="InThisTownTheMoonFellInTheWell" component={McShort} durationInFrames={300} fps={30} width={1080} height={1920} defaultProps={{ ...McShortDefaults, base: "mc-preview/in-this-town-the-moon-fell-in-the-well/short", tail: 0 }} calculateMetadata={mcShortMetadata} />
  </>
);
