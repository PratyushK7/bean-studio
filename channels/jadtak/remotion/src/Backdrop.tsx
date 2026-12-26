import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig, random} from 'remotion';
import {Grade} from './theme';

export type Surface = 'scene' | 'paper' | 'stage' | 'parchment' | 'archive';

// The world behind a card: the scene's own illustration, blurred and graded in the chapter's colours, with a surface
// that suits the card (paper for quotes and sources, a lit stage for dates, parchment for maps). Seeded by line number,
// so no two cards in a row look alike.
export const Backdrop: React.FC<{slug: string; bg: string; grade: Grade; surface: Surface; seed: number}> = ({slug, bg, grade, surface, seed}) => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const t = f / Math.max(durationInFrames, 1);
  const r = (k: string) => random(`${seed}-${k}`);
  const ang = Math.round(r('a') * 360);
  const lx = 20 + r('x') * 60, ly = 15 + r('y') * 40;
  const drift = interpolate(t, [0, 1], [0, (r('d') - 0.5) * 60]);
  const blur = surface === 'stage' ? 26 : surface === 'paper' || surface === 'archive' ? 18 : 10;
  const dim = surface === 'stage' ? 0.72 : surface === 'scene' ? 0.5 : 0.6;
  return (
    <AbsoluteFill style={{background: grade.deep, overflow: 'hidden'}}>
      {surface !== 'parchment' && (
        <Img src={staticFile(`${slug}/frames/${bg}.jpg`)}
          style={{position: 'absolute', width: '115%', height: '115%', left: '-7.5%', top: '-7.5%', objectFit: 'cover',
            filter: `blur(${blur}px) saturate(0.8)`, transform: `translateX(${drift}px) scale(${1.04 + t * 0.05})`}} />
      )}
      {surface === 'parchment' && <Img src={staticFile('paper.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'sepia(0.35) brightness(0.92)'}} />}
      {/* chapter grade */}
      {surface !== 'parchment' && <AbsoluteFill style={{background: `linear-gradient(${ang}deg, ${grade.deep} 0%, ${grade.mid}cc 55%, ${grade.deep}ee 100%)`, opacity: dim + 0.25, mixBlendMode: 'multiply'}} />}
      {surface !== 'parchment' && <AbsoluteFill style={{background: `linear-gradient(${ang + 180}deg, ${grade.deep}00 30%, ${grade.deep}d0 100%)`}} />}
      {/* a warm light that drifts */}
      <AbsoluteFill style={{background: `radial-gradient(ellipse 55% 45% at ${lx + t * 8}% ${ly}%, ${grade.light}${surface === 'stage' ? '40' : '26'} 0%, transparent 70%)`, mixBlendMode: 'screen'}} />
      {surface === 'stage' && <Rays grade={grade} seed={seed} />}
      {surface === 'archive' && <AbsoluteFill style={{background: `repeating-linear-gradient(90deg, transparent 0 118px, ${grade.accent}10 118px 120px)`}} />}
    </AbsoluteFill>
  );
};

const Rays: React.FC<{grade: Grade; seed: number}> = ({grade, seed}) => {
  const f = useCurrentFrame();
  const rot = -20 + random(`r${seed}`) * 40 + f * 0.03;
  return (
    <AbsoluteFill style={{background: `repeating-conic-gradient(from ${rot}deg at 50% -20%, ${grade.light}14 0deg 4deg, transparent 4deg 13deg)`,
      maskImage: 'linear-gradient(to bottom, black, transparent 85%)', WebkitMaskImage: 'linear-gradient(to bottom, black, transparent 85%)', mixBlendMode: 'screen'}} />
  );
};

// film grain, dust and vignette over everything; clean (the Cinema look) keeps a lighter grain and the vignette, no dust
export const FilmLayer: React.FC<{clean?: boolean}> = ({clean}) => {
  const f = useCurrentFrame();
  const ox = Math.floor(random(`gx${f}`) * 512), oy = Math.floor(random(`gy${f}`) * 512);
  const dust = Array.from({length: 26}, (_, k) => {
    const x = (random(`dx${k}`) * 1920 + f * (0.2 + random(`vs${k}`) * 0.6)) % 1960 - 20;
    const y = (random(`dy${k}`) * 1080 - f * (0.15 + random(`vy${k}`) * 0.4) + 2000) % 1100 - 10;
    const s = 1.5 + random(`ds${k}`) * 3.5;
    const o = 0.15 + 0.35 * (0.5 + 0.5 * Math.sin(f / (20 + k) + k));
    return <div key={k} style={{position: 'absolute', left: x, top: y, width: s, height: s, borderRadius: s, background: '#fff6dc', opacity: o, filter: 'blur(0.6px)'}} />;
  });
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {!clean && dust}
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, backgroundPosition: `${ox}px ${oy}px`, opacity: clean ? 0.05 : 0.09, mixBlendMode: 'overlay'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 75% at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)'}} />
    </AbsoluteFill>
  );
};
