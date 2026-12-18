import React from 'react';
import {Composition, continueRender, delayRender, staticFile} from 'remotion';
import {Doc, Sampler, Timeline} from './Doc';
import neem from '../public/neem-karoli-baba-hanuman-ansh/timeline.json';
import pahad from '../public/pahad-ki-sardi-100-saal-pehle/timeline.json';
import nanda from '../public/nanda-devi-nuclear-device/timeline.json';

// the channel fonts, loaded before any frame renders
const fontHandle = delayRender('fonts');
Promise.all([
  new FontFace('Eczar', `url(${staticFile('fonts/Eczar.ttf')})`, {weight: '400 800'}).load(),
  new FontFace('Mukta', `url(${staticFile('fonts/Mukta-Medium.ttf')})`).load(),
  // textures drawn as CSS backgrounds (the film grain) are loaded before any frame renders, so no frame shows without them
  ...['grain.png', 'paper.jpg'].map((f) => new Promise((ok) => { const im = new Image(); im.onload = im.onerror = () => ok(null); im.src = staticFile(f); })),
]).then((fs) => { fs.forEach((f) => f instanceof FontFace && document.fonts.add(f)); continueRender(fontHandle); });

const VIDEOS: Record<string, Timeline> = {
  'neem-karoli-baba-hanuman-ansh': neem as Timeline,
  'pahad-ki-sardi-100-saal-pehle': pahad as Timeline,
  'nanda-devi-nuclear-device': nanda as Timeline,
};

export const Root: React.FC = () => (
  <>
    {Object.entries(VIDEOS).map(([slug, tl]) => (
      <Composition key={slug} id={slug} component={Doc as any} durationInFrames={tl.total} fps={tl.fps} width={1920} height={1080} defaultProps={{slug, timeline: tl}} />
    ))}
    {Object.entries(VIDEOS).map(([slug, tl]) => (
      <Composition key={`s-${slug}`} id={`sample-${slug}`} component={Sampler as any} durationInFrames={tl.shots.length} fps={tl.fps} width={1920} height={1080}
        defaultProps={{slug, timeline: tl, pick: tl.shots.map((s) => s.i), at: 0.75}} />
    ))}
  </>
);
