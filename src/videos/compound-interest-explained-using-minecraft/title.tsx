import { useEffect, useMemo } from 'react';
import { CanvasTexture, SRGBColorSpace } from 'three';

/** Exact owner wording, rendered on the physical mint sign. The caption
 * system still follows the unedited spoken words independently. */
export const OPENING_TITLE = 'compound Interest Explained using minecraft';

export function ColdOpenLettering() {
  const map = useMemo(() => {
    const canvas = document.createElement('canvas');
    canvas.width = 1024;
    canvas.height = 384;
    const ctx = canvas.getContext('2d')!;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round';
    const rows = [OPENING_TITLE.slice(0,17), OPENING_TITLE.slice(18)];
    rows.forEach((text, i) => {
      ctx.font = `900 ${i === 0 ? 113 : 79}px system-ui, sans-serif`;
      ctx.strokeStyle = '#111c30';
      ctx.lineWidth = 13;
      ctx.strokeText(text, 512, i === 0 ? 122 : 255, 938);
      ctx.fillStyle = i === 0 ? '#7afac0' : '#fff1ce';
      ctx.fillText(text, 512, i === 0 ? 122 : 255, 938);
    });
    const texture = new CanvasTexture(canvas);
    texture.colorSpace = SRGBColorSpace;
    return texture;
  }, []);
  useEffect(() => () => map.dispose(), [map]);
  return <mesh position={[0,0,.073]}>
    <planeGeometry args={[2.72,1.02]} />
    <meshBasicMaterial map={map} alphaTest={.35} transparent toneMapped={false} />
  </mesh>;
}
