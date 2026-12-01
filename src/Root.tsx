import { Composition } from "remotion";
import { FILMS } from "./registry";
import { film as chickenPilot } from "./pilots/chickens-had-the-keys/film";
import { film as wardenPilot } from "./pilots/in-this-town-we-couldnt-make-a-sound/film";
import { SCENERY } from "./scenery";

export const RemotionRoot: React.FC = () => (
  <>
    {[...FILMS, chickenPilot, wardenPilot, ...SCENERY].map((film) => (
      <Composition
        key={film.id}
        id={film.id}
        component={film.Component}
        durationInFrames={film.durationInFrames}
        fps={film.fps}
        width={film.width}
        height={film.height}
      />
    ))}
  </>
);
