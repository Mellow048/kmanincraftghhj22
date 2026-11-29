import { Composition } from "remotion";
import { FILMS } from "./registry";
import { film as chickenPilot } from "./pilots/chickens-had-the-keys/film";
import { felintProof } from "./pilots/directing-proof/felint";
import { miraProof } from "./pilots/directing-proof/mira";
import { film as pumpkinShort } from "./pilots/the-enderman-who-stole-my-pumpkin/film";
import { film as bridgeProof } from "./pilots/bridge-opening-proof/film";
import { film as catShort } from "./pilots/my-cat-stopped-a-creeper/film";
import { film as bellShort } from "./pilots/the-bell-above-the-slime-block/film";
import { SCENERY } from "./scenery";

export const RemotionRoot: React.FC = () => (
  <>
    {[...FILMS, chickenPilot, felintProof, miraProof, pumpkinShort, bridgeProof, catShort, bellShort, ...SCENERY].map((film) => (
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
