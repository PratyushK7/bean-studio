import React from 'react';
import {Composition, continueRender, delayRender, staticFile} from 'remotion';
import {Doc, Sampler, Timeline} from './Doc';
import {Lab, LAB_LEN, SAMPLES} from './Lab';
import {AbsoluteFill, Freeze, Sequence, useCurrentFrame} from 'remotion';
import {MOTION_TYPES} from './Motion';
import insaanLab from '../public/insaan-kaise-bana/motion-lab.json';
import neem from '../public/neem-karoli-baba-hanuman-ansh/timeline.json';
import pahad from '../public/pahad-ki-sardi-100-saal-pehle/timeline.json';
import nanda from '../public/nanda-devi-nuclear-device/timeline.json';
import shaadi from '../public/pahad-ki-shaadi-100-saal-pehle/timeline.json';
import insaan from '../public/insaan-kaise-bana/timeline.json';

// the channel fonts, loaded before any frame renders
const fontHandle = delayRender('fonts');
Promise.all([
  new FontFace('Eczar', `url(${staticFile('fonts/Eczar.ttf')})`, {weight: '400 800'}).load(),
  new FontFace('Mukta', `url(${staticFile('fonts/Mukta-Medium.ttf')})`).load(),
  new FontFace('Khand', `url(${staticFile('fonts/Khand-Bold.ttf')})`, {weight: '700'}).load(),
  // textures drawn as CSS backgrounds (the film grain) are loaded before any frame renders, so no frame shows without them
  ...['grain.png', 'paper.jpg'].map((f) => new Promise((ok) => { const im = new Image(); im.onload = im.onerror = () => ok(null); im.src = staticFile(f); })),
]).then((fs) => { fs.forEach((f) => f instanceof FontFace && document.fonts.add(f)); continueRender(fontHandle); });

// the first three videos keep the classic cards; every later video uses the Cinema look (Cinema.tsx)
const CLASSIC = new Set(['neem-karoli-baba-hanuman-ansh', 'pahad-ki-sardi-100-saal-pehle', 'nanda-devi-nuclear-device']);
const lookOf = (slug: string) => (CLASSIC.has(slug) ? 'classic' : 'cinema');

const VIDEOS: Record<string, Timeline> = {
  'neem-karoli-baba-hanuman-ansh': neem as Timeline,
  'pahad-ki-sardi-100-saal-pehle': pahad as Timeline,
  'nanda-devi-nuclear-device': nanda as Timeline,
  'pahad-ki-shaadi-100-saal-pehle': shaadi as Timeline,
  'insaan-kaise-bana': insaan as Timeline,
};

const MotionLab: React.FC<{scenes: {type: string; props: any; text: string; dur: number}[]}> = ({scenes}) => {
  let at = 0;
  return <AbsoluteFill style={{background: '#000'}}>{scenes.map((sc, k) => { const M = MOTION_TYPES[sc.type]; const from = at; at += sc.dur;
    return <Sequence key={k} from={from} durationInFrames={sc.dur}><M p={sc.props} text={sc.text} /></Sequence>; })}</AbsoluteFill>;
};

// one frame per scene, frozen at a point of its length (for reviewing every scene in one render)
const MotionSheet: React.FC<{scenes: {type: string; props: any; text: string; dur: number}[]; at: number}> = ({scenes, at}) => {
  const k = useCurrentFrame(); const sc = scenes[k]; const M = MOTION_TYPES[sc.type]; const fr = Math.round(sc.dur * at);
  return <Sequence durationInFrames={sc.dur}><Freeze frame={fr}><M p={sc.props} text={sc.text} /></Freeze></Sequence>;
};

export const Root: React.FC = () => (
  <>
    {Object.entries(VIDEOS).map(([slug, tl]) => (
      <Composition key={slug} id={slug} component={Doc as any} durationInFrames={tl.total} fps={tl.fps} width={1920} height={1080} defaultProps={{slug, timeline: tl, look: lookOf(slug)}} />
    ))}
    {Object.entries(VIDEOS).map(([slug, tl]) => (
      <Composition key={`s-${slug}`} id={`sample-${slug}`} component={Sampler as any} durationInFrames={tl.shots.length} fps={tl.fps} width={1920} height={1080}
        defaultProps={{slug, timeline: tl, pick: tl.shots.map((s) => s.i), at: 0.75, look: lookOf(slug)}} />
    ))}
    {/* code-made motion scenes (Motion.tsx): every motion line of insaan-kaise-bana with its own text and scratch length */}
    <Composition id="motion-lab-insaan" component={MotionLab as any} durationInFrames={insaanLab.reduce((a: number, s: any) => a + s.dur, 0)} fps={30} width={1920} height={1080}
      defaultProps={{scenes: insaanLab}} />
    <Composition id="motion-sheet-insaan" component={MotionSheet as any} durationInFrames={insaanLab.length} fps={30} width={1920} height={1080}
      defaultProps={{scenes: insaanLab, at: 0.75}} />
    {/* the style lab: three card directions for the owner to choose from (Lab.tsx) */}
    {['gazetteer', 'cinema', 'aipan'].map((look) => (
      <Composition key={look} id={`lab-${look}`} component={Lab as any} durationInFrames={SAMPLES.length * LAB_LEN} fps={30} width={1920} height={1080} defaultProps={{look}} />
    ))}
  </>
);
