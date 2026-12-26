import React, {useMemo} from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {geoEquirectangular, geoGraticule10, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
import land from 'world-atlas/land-50m.json';
import {evolvePath} from '@remotion/paths';
import {MARI} from './Cinema';

// Code-made motion scenes for the stretches where a still can't show change (routes, spread, time, loss), in the Cinema
// look (dark ground, Khand, white and marigold, grain, vignette). A script line of kind "motion" carries
// {"type": <scene>, "props": {...}}; Doc.tsx plays it full screen for the line's length. Each scene times its beats to the
// words of its own line (the shot's text), so they land right with any voice take.
// Maps draw coastlines only (Natural Earth land via world-atlas), never country borders, so no contested border is drawn.
// Everything is schematic: routes, regions and drawings are approximate and drawn as such, never passed off as footage.
const W = 1920, H = 1080;
const BLUE = '#8fb3c9', ASH = '#9aa0a6', INKW = '#e8e2d4';
const K = (size: number, color = '#fff'): React.CSSProperties => ({fontFamily: 'Khand', fontWeight: 700, fontSize: size, color, lineHeight: 1,
  letterSpacing: 1, textShadow: '0 4px 24px rgba(0,0,0,.85)', whiteSpace: 'nowrap'});
// safe on very short shots: a range that ends before it starts is a step at its start
const ease = (f: number, a: number, b: number) => b <= a ? (f >= a ? 1 : 0) : interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
const easeIO = (f: number, a: number, b: number) => b <= a ? (f >= a ? 1 : 0) : interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});

export type MP = {p: any; text?: string};

// the frame where a word of the line is spoken: its place in the text, times the shot's length (with a little lead-in)
const useWord = (text = '') => {
  const {durationInFrames, fps} = useVideoConfig();
  const speech = Math.max(fps, durationInFrames - Math.round(0.4 * fps));
  return (word: string, fallback = 0.5) => {
    const k = text.toLowerCase().indexOf(word.toLowerCase());
    return Math.round((k < 0 ? fallback : k / Math.max(1, text.length)) * speech);
  };
};

const Frame: React.FC<{children: React.ReactNode; zoom?: [number, number]; origin?: string}> = ({children, zoom = [1, 1.05], origin = '50% 50%'}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const z = interpolate(f, [0, Math.max(1, durationInFrames)], zoom);
  return (
    <AbsoluteFill style={{background: '#07090c', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: origin}}>{children}</AbsoluteFill>
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('grain.png')})`, opacity: 0.08, mixBlendMode: 'screen', backgroundPosition: `${(f * 37) % 300}px ${(f * 53) % 300}px`}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.75) 100%)'}} />
    </AbsoluteFill>
  );
};

const Label: React.FC<{x: number; y: number; a: number; text: string; sub?: string; size?: number; color?: string; right?: boolean; center?: boolean}> =
  ({x, y, a, text, sub, size = 64, color = '#fff', right, center}) => (
    <div style={{position: 'absolute', left: right || center ? undefined : x, right: right ? W - x : undefined, top: y, opacity: a,
      transform: `translate(${center ? '-50%' : '0'}, ${(1 - a) * 16}px)`, ...(center ? {left: x} : {}), textAlign: right ? 'right' : center ? 'center' : 'left'}}>
      <div style={K(size, color)}>{text}</div>
      {sub && <div style={{...K(Math.round(size * 0.48), '#cfc8b8'), marginTop: 6}}>{sub}</div>}
    </div>
  );

// ---------- maps ----------
type BBox = [[number, number], [number, number]];
const useMap = (bbox: BBox) => useMemo(() => {
  const [[w, s], [e, n]] = bbox;
  const proj = geoEquirectangular().fitExtent([[60, 40], [W - 60, H - 40]], {type: 'Feature', geometry: {type: 'Polygon', coordinates: [[[w, s], [w, n], [e, n], [e, s], [w, s]]]}} as any);
  return {proj, path: geoPath(proj), lands: feature(land as any, (land as any).objects.land) as any, grat: geoGraticule10()};
}, [bbox[0][0], bbox[0][1], bbox[1][0], bbox[1][1]]);

const Land: React.FC<{m: ReturnType<typeof useMap>; draw: number}> = ({m, draw}) => (
  <>
    <path d={m.path(m.grat) || ''} stroke="#fff" strokeOpacity={0.05 * draw} fill="none" strokeWidth={1} />
    <path d={m.path(m.lands) || ''} fill="#151a20" fillOpacity={draw} stroke={INKW} strokeOpacity={0.55} strokeWidth={1.4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} />
  </>
);
const Defs = () => (
  <defs>
    <radialGradient id="glow"><stop offset="0" stopColor={MARI} stopOpacity=".75" /><stop offset=".55" stopColor={MARI} stopOpacity=".22" /><stop offset="1" stopColor={MARI} stopOpacity="0" /></radialGradient>
    <radialGradient id="cool"><stop offset="0" stopColor={BLUE} stopOpacity=".55" /><stop offset=".6" stopColor={BLUE} stopOpacity=".15" /><stop offset="1" stopColor={BLUE} stopOpacity="0" /></radialGradient>
    <radialGradient id="ash"><stop offset="0" stopColor={ASH} stopOpacity=".35" /><stop offset="1" stopColor={ASH} stopOpacity="0" /></radialGradient>
    <filter id="ashTex"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves={4} seed={7} /><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .46  0 0 0 0 .47  0 0 0 1.2 -0.2" /></filter>
  </defs>
);
// a route that draws itself (dotted, marigold), with an arrow head when it arrives
const Route: React.FC<{pts: [number, number][]; t: number; color?: string}> = ({pts, t, color = MARI}) => {
  if (pts.length < 2) return null;
  const d = 'M' + pts.map((p) => p.join(' ')).join(' L');
  const id = `rm${Math.round(pts[0][0])}${Math.round(pts[0][1])}${pts.length}`;
  const [a, b] = pts.slice(-2); const ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
  return (
    <>
      <mask id={id}><path d={d} stroke="#fff" strokeWidth={16} fill="none" strokeLinecap="round" strokeLinejoin="round" {...evolvePath(Math.min(1, t), d)} /></mask>
      <path d={d} stroke={color} strokeWidth={5} fill="none" strokeLinecap="round" strokeDasharray="2 16" mask={`url(#${id})`} opacity={0.95} />
      {t > 0.98 && <path d="M-14 -11 L4 0 L-14 11" transform={`translate(${b[0]} ${b[1]}) rotate(${ang})`} stroke={color} strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />}
    </>
  );
};
const Pin: React.FC<{x: number; y: number; a: number; color?: string}> = ({x, y, a, color = MARI}) => (
  <g opacity={a} transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * a})`}><circle r={22} fill="url(#glow)" /><circle r={7} fill={color} /></g>
);

// 1. four kinds of humans at once, then only us (lines "Europe ki thand mein Neanderthal…" and "Aaj inmein se sirf ek bacha hai")
const FOUR = [
  {at: [14, 48] as [number, number], r: [210, 120], label: 'Neanderthal', sub: 'Europe', word: 'Neanderthal', lab: [-60, -170], right: true},
  {at: [86, 52] as [number, number], r: [170, 95], label: 'Denisovan', sub: 'Siberia', word: 'Denisovan', lab: [60, -150]},
  {at: [120.5, -8.6] as [number, number], r: [70, 44], label: 'Flores ke chhote insaan', sub: 'Indonesia', word: 'chhote', lab: [-150, 50], size: 60},
  {at: [27, 4] as [number, number], r: [190, 230], label: 'Hum', sub: 'Africa', word: 'hum.', lab: [-230, -60], right: true, keep: true},
];
export const FourHumans: React.FC<MP & {audio?: string}> = ({p = {}, text = '', audio}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const m = useMap([[-22, -20], [150, 66]]);
  const two = p.part === 2;
  const draw = two ? 1 : ease(f, 0, 1.4 * fps);
  const gone = two ? ease(f, durationInFrames * 0.35, durationInFrames * 0.35 + 0.8 * fps) : 0;
  const route = [[38, 8], [44, 14], [52, 20], [62, 24]].map((q) => m.proj(q as [number, number]) as [number, number]);
  const on = (w: string) => (two ? -999 : at(w, 0.9));
  const rt = two ? 1 : ease(f, at('phailte', 0.85), at('phailte', 0.85) + 1.6 * fps);
  return (
    <Frame zoom={two ? [1.08, 1.12] : [1, 1.08]} origin="52% 48%">
      {audio && <Audio src={staticFile(audio)} />}
      <svg width={W} height={H}>
        <Defs /><Land m={m} draw={draw} />
        {FOUR.map((q, k) => {
          const [x, y] = m.proj(q.at) as [number, number]; const s0 = on(q.word);
          const a = two ? 1 : ease(f, s0, s0 + 0.7 * fps);
          const fade = q.keep ? 1 + 0.25 * gone : 1 - 0.85 * gone;
          return <ellipse key={k} cx={x} cy={y} rx={q.r[0] * a} ry={q.r[1] * a} fill={q.keep || gone < 0.5 ? 'url(#glow)' : 'url(#ash)'} opacity={a * fade} />;
        })}
        <Route pts={route} t={rt} />
      </svg>
      {FOUR.map((q, k) => {
        const [x, y] = m.proj(q.at) as [number, number]; const s0 = on(q.word);
        const a = two ? 1 : ease(f, s0 + 4, s0 + 0.8 * fps);
        return (
          <div key={k} style={{position: 'absolute', inset: 0, filter: `grayscale(${q.keep ? 0 : gone})`}}>
            <Label x={x + q.lab[0]} y={y + q.lab[1]} a={a * (q.keep ? 1 : 1 - 0.7 * gone)} text={q.label} sub={q.sub} right={q.right}
              size={q.keep ? 110 + 50 * gone : q.size || 72} color={q.keep ? MARI : '#fff'} />
          </div>
        );
      })}
    </Frame>
  );
};

// 9 + 11. routes out of Africa: Homo erectus to Dmanisi; our species along the coast to India and Australia
const ROUTES: Record<string, {bbox: BBox; pts: [number, number][]; pins: {at: [number, number]; label: string; sub?: string; word: string; lab: [number, number]; right?: boolean}[]; zones?: boolean; done?: number}> = {
  erectus: {bbox: [[-5, -15], [85, 52]], pts: [[36, 2], [38, 14], [35, 30], [38, 37], [44.3, 41.3]],
    pins: [{at: [44.3, 41.3], label: 'Dmanisi', sub: '18 lakh saal', word: 'chhodne', lab: [30, -90]}, {at: [36, 2], label: 'Africa', word: 'homo', lab: [-40, 30], right: true}]},
  sapiens: {bbox: [[-15, -40], [150, 62]], pts: [[38, 6], [43, 12.5], [52, 16], [58, 21], [66, 24], [72, 20]], zones: true,
    pins: [{at: [38, 6], label: 'Africa', word: 'africa', lab: [-40, 20], right: true}]},
  sapiens2: {bbox: [[-15, -40], [150, 62]], pts: [[38, 6], [43, 12.5], [52, 16], [58, 21], [66, 24], [72, 20], [76, 10], [80, 8], [95, 10], [103, 2], [112, -7], [125, -10], [134, -16]], zones: true, done: 6,
    pins: [{at: [78, 20], label: 'Bharat', word: 'bharat', lab: [10, -40]}, {at: [134, -22], label: 'Australia', word: 'australia', lab: [-20, 30], right: true}]},
};
export const RouteScene: React.FC<MP> = ({p, text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const R = ROUTES[p.part] || ROUTES.erectus; const m = useMap(R.bbox);
  const draw = R.done ? 1 : ease(f, 0, 1.2 * fps);
  const pts = R.pts.map((q) => m.proj(q) as [number, number]);
  const done = R.done || 0;
  const t = easeIO(f, 0.8 * fps, durationInFrames * 0.75);
  const n = done + (pts.length - 1 - done) * t; const whole = Math.floor(n);
  const shown = pts.slice(0, whole + 1);
  if (whole < pts.length - 1) { const a = pts[whole], b = pts[whole + 1], r = n - whole; shown.push([a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r]); }
  const zones = R.zones ? [{at: [20, 48] as [number, number], r: [230, 120], label: 'Neanderthal'}, {at: [92, 50] as [number, number], r: [210, 110], label: 'Denisovan'}] : [];
  const za = ease(f, at('neanderthal', 0.6), at('neanderthal', 0.6) + 0.8 * fps);
  return (
    <Frame zoom={[1, 1.06]}>
      <svg width={W} height={H}>
        <Defs /><Land m={m} draw={draw} />
        {zones.map((z, k) => { const [x, y] = m.proj(z.at) as [number, number]; return <ellipse key={k} cx={x} cy={y} rx={z.r[0]} ry={z.r[1]} fill="url(#cool)" opacity={R.done ? 1 : za} />; })}
        <Route pts={shown} t={1} />
        {R.pins.map((q, k) => { const [x, y] = m.proj(q.at) as [number, number]; const s0 = at(q.word, 0.7); return <Pin key={k} x={x} y={y} a={ease(f, s0, s0 + 0.5 * fps)} />; })}
      </svg>
      {zones.map((z, k) => { const [x, y] = m.proj(z.at) as [number, number]; return <Label key={k} x={x} y={y - 30} a={R.done ? 0.85 : za * 0.85} text={z.label} size={52} color={BLUE} center />; })}
      {R.pins.map((q, k) => { const [x, y] = m.proj(q.at) as [number, number]; const s0 = at(q.word, 0.7); return <Label key={k} x={x + q.lab[0]} y={y + q.lab[1]} a={ease(f, s0 + 3, s0 + 0.6 * fps)} text={q.label} sub={q.sub} right={q.right} size={64} color={MARI} />; })}
    </Frame>
  );
};

// 12. Toba's ash drifting from Sumatra over India
export const TobaAsh: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const m = useMap([[58, -14], [122, 36]]);
  const [sx, sy] = m.proj([98.8, 2.7]) as [number, number];
  const [ix, iy] = m.proj([79, 20]) as [number, number];
  const spread = easeIO(f, 0, durationInFrames * 0.85);
  const parts = useMemo(() => Array.from({length: 420}, (_, k) => {
    const r = (s: number) => { const x = Math.sin(k * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };
    return {tx: r(1), ty: r(2), d: r(3), s: 3 + r(4) * 9, o: 0.25 + r(5) * 0.5};
  }), []);
  const cnt = Math.round(5 * ease(f, at('paanch', 0.7), at('paanch', 0.7) + 1.2 * fps));
  return (
    <Frame zoom={[1, 1.05]}>
      <svg width={W} height={H}>
        <Defs /><Land m={m} draw={1} />
        <circle cx={ix} cy={iy} r={520 * spread} fill="url(#ash)" opacity={0.9 * spread} />
        {parts.map((q, k) => {
          const lag = q.d * 0.5; const t = Math.max(0, Math.min(1, (spread - lag) / (1 - lag)));
          const x = sx + (ix - sx + (q.tx - 0.5) * 900) * t, y = sy + (iy - sy + (q.ty - 0.5) * 700) * t;
          return t > 0 ? <circle key={k} cx={x} cy={y} r={q.s} fill={ASH} opacity={q.o * Math.min(1, t * 3)} /> : null;
        })}
        <Pin x={sx} y={sy} a={1} color="#ff7a3c" />
      </svg>
      <Label x={sx + 30} y={sy + 10} a={1} text="Toba" sub="Sumatra" size={60} color="#ff9a5c" />
      <div style={{position: 'absolute', right: 120, bottom: 110, textAlign: 'right', opacity: cnt > 0 ? 1 : 0}}>
        <div style={K(150, MARI)}>{cnt} cm</div><div style={{...K(48, '#cfc8b8'), marginTop: 8}}>raakh, poore Bharat par</div>
      </div>
    </Frame>
  );
};

// ---------- drawn scenes ----------
// 2. Piltdown: a human cranium, an ape jaw and filed teeth come together as one skull, or come apart again
export const Piltdown: React.FC<MP> = ({p, text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const apart = p.part === 'apart';
  const come = apart ? 1 : easeIO(f, 0.3 * fps, 1.8 * fps);
  const split = apart ? easeIO(f, 0.6 * fps, 1.8 * fps) : 0;
  const k = (1 - come) + split;
  const cx = W / 2 - 60, cy = H / 2 - 20;
  const parts = [
    {d: 'M -250 40 C -260 -160 -80 -260 70 -250 C 220 -240 300 -120 290 20 C 270 60 240 70 200 70 L -230 70 Z', dx: -380, dy: -60, label: apart ? 'Madhyakaal ka insaan' : 'Insaan jaisa bada dimaag', word: apart ? 'madhyakaal' : 'dimaag', ly: -330},
    {d: 'M -120 100 C -110 200 -20 250 90 240 C 200 230 250 170 240 90 L 200 80 C 190 150 140 190 80 192 C 10 194 -60 160 -70 95 Z', dx: 300, dy: 170, label: apart ? 'Orangutan ka jabda' : 'Bandar jaisa jabda', word: apart ? 'orangutan' : 'jabda', ly: 300},
    {d: 'M -40 92 h 24 v 34 h -24 Z M -8 92 h 24 v 36 h -24 Z M 24 92 h 24 v 36 h -24 Z M 56 92 h 24 v 34 h -24 Z', dx: -240, dy: 300, label: apart ? 'Chimpanzee ke daant' : '', word: 'chimpanzee', ly: 200},
  ];
  return (
    <Frame zoom={[1, 1.04]}>
      <svg width={W} height={H}>
        <Defs />
        <g transform={`translate(${cx} ${cy})`}>
          {parts.map((q, i) => {
            const a = apart ? 1 : ease(f, 0, 0.6 * fps);
            return <path key={i} d={q.d} transform={`translate(${q.dx * k} ${q.dy * k})`} fill={i === 0 ? '#2a2620' : '#231f1a'} fillOpacity={0.9}
              stroke={apart && split > 0.5 ? (i === 0 ? INKW : MARI) : INKW} strokeWidth={4} opacity={a} strokeLinejoin="round" />;
          })}
          <circle cx={-120} cy={-40} r={34} fill="none" stroke={INKW} strokeOpacity={0.5} strokeWidth={3} transform={`translate(${parts[0].dx * k} ${parts[0].dy * k})`} />
        </g>
      </svg>
      {parts.map((q, i) => {
        if (!q.label) return null; const s0 = at(q.word, 0.3 + i * 0.25);
        const x = cx + q.dx * (apart ? 1 : 0) * 1 + (apart ? 0 : (i === 0 ? -40 : 40));
        const y = cy + (apart ? q.dy : 0) + q.ly * (apart ? 0.35 : 1);
        return <Label key={i} x={x} y={y} a={ease(f, s0, s0 + 0.6 * fps)} text={q.label} size={62} color={i === 0 ? '#fff' : MARI} center />;
      })}
    </Frame>
  );
};

// 3. one trunk grows and forks: chimpanzee one way, human the other
export const TreeSplit: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const trunk = 'M 960 1000 C 960 860 955 760 960 620';
  const left = 'M 960 620 C 900 520 720 430 560 300';
  const right = 'M 960 620 C 1020 520 1200 430 1360 300';
  const t1 = easeIO(f, 0, 1.2 * fps), fork = at('chachera', 0.3), t2 = easeIO(f, Math.max(1.2 * fps, fork - 0.3 * fps), Math.max(1.2 * fps, fork - 0.3 * fps) + fps);
  const one = at('ek the', 0.55), when = at('saath', 0.75);
  const st = (d: string, t: number, c: string, w = 10) => <path d={d} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" {...evolvePath(t, d)} />;
  return (
    <Frame zoom={[1, 1.05]} origin="50% 60%">
      <svg width={W} height={H}><Defs />{st(trunk, t1, INKW)}{st(left, t2, BLUE)}{st(right, t2, MARI)}
        <circle cx={960} cy={620} r={14 + 26 * ease(f, one, one + 0.5 * fps)} fill={MARI} opacity={ease(f, fork, fork + 10)} /></svg>
      <Label x={1010} y={680} a={ease(f, one, one + 0.6 * fps)} text="Saanjhe purvaj" size={48} color="#cfc8b8" />
      <Label x={540} y={200} a={t2} text="Chimpanzee" size={80} color={BLUE} center />
      <Label x={1380} y={200} a={t2} text="Insaan" size={92} color={MARI} center />
      <Label x={1010} y={600} a={ease(f, when, when + 0.6 * fps)} text="60–70 lakh saal pehle" size={46} color="#fff" />
    </Frame>
  );
};

// 6. Lucy: a drawn skeleton lights up bone by bone until 40 percent of it is there
const BONES: [number, number, number, number][] = [
  [960, 210, 960, 210], [960, 270, 960, 300], [960, 300, 960, 470], [905, 330, 1015, 330], [900, 370, 1020, 370], [905, 410, 1015, 410], [915, 450, 1005, 450],
  [905, 300, 840, 330], [1015, 300, 1080, 330], [840, 330, 815, 450], [1080, 330, 1105, 450], [815, 450, 805, 560], [1105, 450, 1115, 560],
  [905, 500, 1015, 500], [910, 520, 905, 520], [930, 520, 905, 670], [990, 520, 1015, 670], [905, 670, 900, 820], [1015, 670, 1020, 820],
  [900, 820, 870, 840], [1020, 820, 1050, 840], [960, 470, 960, 500], [940, 520, 980, 520], [800, 565, 790, 600], [1120, 565, 1130, 600],
];
const LIT = [0, 2, 7, 9, 11, 13, 15, 17, 3, 5];   // 10 of 25 drawn bones: 40 percent
export const Lucy40: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const draw = ease(f, 0, 0.8 * fps), lit = easeIO(f, 0.6 * fps, durationInFrames * 0.8);
  const nLit = Math.round(lit * LIT.length);
  return (
    <Frame zoom={[1, 1.04]}>
      <svg width={W} height={H}>
        <Defs />
        {BONES.map(([x1, y1, x2, y2], i) => {
          const on = LIT.indexOf(i) > -1 && LIT.indexOf(i) < nLit;
          return i === 0 ? <circle key={i} cx={x1} cy={y1 + 10} r={52} fill="none" stroke={on ? MARI : INKW} strokeOpacity={on ? 1 : 0.28 * draw} strokeWidth={on ? 9 : 5} />
            : <line key={i} x1={x1} y1={y1} x2={x2} y2={y2} stroke={on ? MARI : INKW} strokeOpacity={on ? 1 : 0.28 * draw} strokeWidth={on ? 11 : 6} strokeLinecap="round" />;
        })}
      </svg>
      <div style={{position: 'absolute', left: 1250, top: 380}}><div style={K(190, MARI)}>{Math.round(40 * lit)}%</div>
        <div style={{...K(50, '#cfc8b8'), marginTop: 10}}>ek hi kankaal</div></div>
      <Label x={420} y={420} a={ease(f, durationInFrames * 0.5, durationInFrames * 0.5 + 0.6 * fps)} text="32 lakh saal" size={70} color="#fff" center />
    </Frame>
  );
};

// 7. Laetoli: footprints press into the grey ash one after another, with old rain pits around them
export const Footprints: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const steps = 14, t = easeIO(f, 0.4 * fps, durationInFrames * 0.85);
  const pits = useMemo(() => Array.from({length: 160}, (_, k) => { const r = (s: number) => { const x = Math.sin(k * 91.7 + s * 47.3) * 9631.17; return x - Math.floor(x); }; return [r(1) * W, r(2) * H, 2 + r(3) * 4]; }), []);
  const foot = (x: number, y: number, flip: boolean, a: number, key: string) => (
    <g key={key} transform={`translate(${x} ${y}) rotate(90) scale(${flip ? -1 : 1} 1)`} opacity={a}>
      <ellipse cx={0} cy={18} rx={26} ry={52} fill="#1d1f22" stroke="#5c6066" strokeWidth={2} />
      {[-18, -6, 6, 17].map((tx, i) => <circle key={i} cx={tx} cy={-46 + Math.abs(tx) * 0.3} r={i === 0 ? 11 : 7} fill="#1d1f22" stroke="#5c6066" strokeWidth={2} />)}
    </g>
  );
  const metres = Math.round(24 * ease(f, at('chaubees', 0.5), at('chaubees', 0.5) + 1.5 * fps));
  return (
    <Frame zoom={[1.06, 1]} origin="30% 50%">
      <svg width={W} height={H}>
        <Defs />
        <rect width={W} height={H} filter="url(#ashTex)" opacity={0.9} />
        {pits.map(([x, y, r], k) => <circle key={k} cx={x} cy={y} r={r} fill="#2a2c2f" opacity={0.7} />)}
        {Array.from({length: steps}, (_, i) => {
          const a = ease(t * steps, i, i + 0.6);
          return [foot(150 + i * 125, 470 + (i % 2) * 80, i % 2 === 1, a, `a${i}`), foot(190 + i * 120, 700 + (i % 2) * 70, i % 2 === 1, ease(t * steps, i + 0.4, i + 1), `b${i}`)];
        })}
      </svg>
      <div style={{position: 'absolute', right: 110, top: 90, textAlign: 'right', opacity: metres ? 1 : 0}}><div style={K(140, MARI)}>{metres} metre</div>
        <div style={{...K(46, '#e2dcd0'), marginTop: 8}}>do pairon par</div></div>
    </Frame>
  );
};

// 13. Jwalapuram: soil layers stack up, tools below the Toba ash band and tools above it
export const Layers: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  const b0 = ease(f, 0, 0.6 * fps), b1 = ease(f, at('neeche', 0.45) - 8, at('neeche', 0.45) + 0.5 * fps),
    b2 = ease(f, at('parat', 0.35) - 10, at('parat', 0.35) + 0.5 * fps), b3 = ease(f, at('upar', 0.85) - 8, at('upar', 0.85) + 0.5 * fps);
  const axe = (x: number, y: number, a: number, k: string) => <path key={k} d="M0 -38 C 24 -20 26 22 0 40 C -26 22 -24 -20 0 -38 Z" transform={`translate(${x} ${y})`} fill="#c9a26b" stroke="#3a2c1a" strokeWidth={3} opacity={a} />;
  const band = (y: number, h: number, c: string, a: number) => <rect x={560} y={y + (1 - a) * 40} width={1240} height={h} fill={c} opacity={a} />;
  return (
    <Frame zoom={[1, 1.04]}>
      <svg width={W} height={H}>
        {band(780, 200, '#5a4430', b0)}{band(600, 180, '#6b5238', b1)}{band(510, 90, '#b9bcc0', b2)}{band(330, 180, '#6b5238', b3)}
        {[720, 1010, 1300, 1590].map((x, i) => axe(x, 690, b1, `l${i}`))}
        {[840, 1180, 1500].map((x, i) => axe(x, 420, b3, `u${i}`))}
      </svg>
      <Label x={510} y={660} a={b1} text="Auzaar" size={58} color={MARI} right />
      <Label x={510} y={530} a={b2} text="Toba ki raakh" size={58} color="#e2e4e6" right />
      <Label x={510} y={390} a={b3} text="Auzaar" size={58} color={MARI} right />
    </Frame>
  );
};

// 14. we met: our line and the Neanderthal line run in, braid and go on as one
export const Braid: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const t = easeIO(f, 0, durationInFrames * 0.8);
  const ours = 'M 80 640 C 500 640 700 560 960 540 S 1500 540 1860 540';
  const theirs = 'M 80 300 C 450 320 700 480 960 540 S 1500 548 1860 552';
  const meet = ease(f, at('mile', 0.6) - 6, at('mile', 0.6) + 0.6 * fps);
  return (
    <Frame zoom={[1, 1.05]}>
      <svg width={W} height={H}>
        <path d={theirs} stroke={BLUE} strokeWidth={8} fill="none" strokeLinecap="round" {...evolvePath(t, theirs)} />
        <path d={ours} stroke={MARI} strokeWidth={12} fill="none" strokeLinecap="round" {...evolvePath(t, ours)} />
        <circle cx={960} cy={540} r={40 * meet} fill="url(#glow)" />
        <defs><radialGradient id="glow"><stop offset="0" stopColor={MARI} stopOpacity=".8" /><stop offset="1" stopColor={MARI} stopOpacity="0" /></radialGradient></defs>
      </svg>
      <Label x={110} y={230} a={ease(f, 0, 0.6 * fps)} text="Neanderthal" size={60} color={BLUE} />
      <Label x={110} y={670} a={ease(f, 0, 0.6 * fps)} text="Hamare purvaj" size={60} color={MARI} />
      <Label x={1450} y={600} a={ease(f, at('bachche', 0.85), at('bachche', 0.85) + 0.6 * fps)} text="~2% Neanderthal DNA" sub="Africa ke bahar ke insaanon mein" size={56} color="#fff" />
    </Frame>
  );
};

// 15. Denny's parents: a Neanderthal line and a Denisovan line meet in one point
export const DennyLines: React.FC<MP> = () => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const t = easeIO(f, 0, Math.min(durationInFrames * 0.6, 1.4 * fps));
  const l = 'M 140 300 C 500 320 760 460 960 560', r = 'M 1780 300 C 1420 320 1160 460 960 560';
  const g = ease(f, Math.min(durationInFrames * 0.6, 1.4 * fps) - 4, durationInFrames);
  return (
    <Frame zoom={[1, 1.06]} origin="50% 55%">
      <svg width={W} height={H}>
        <defs><radialGradient id="dg"><stop offset="0" stopColor="#fff" stopOpacity=".9" /><stop offset=".4" stopColor={MARI} stopOpacity=".5" /><stop offset="1" stopColor={MARI} stopOpacity="0" /></radialGradient></defs>
        <path d={l} stroke={BLUE} strokeWidth={10} fill="none" strokeLinecap="round" {...evolvePath(t, l)} />
        <path d={r} stroke="#d9a35b" strokeWidth={10} fill="none" strokeLinecap="round" {...evolvePath(t, r)} />
        <circle cx={960} cy={560} r={90 * g} fill="url(#dg)" />
      </svg>
      <Label x={150} y={190} a={1} text="Maa" sub="Neanderthal" size={70} color={BLUE} />
      <Label x={1770} y={190} a={ease(f, 0, 0.5 * fps)} text="Pita" sub="Denisovan" size={70} color="#d9a35b" right />
      <Label x={960} y={680} a={g} text="Ek beti" size={74} color="#fff" center />
    </Frame>
  );
};

// 16. the roof of the world: a dot climbs to 4,000 m and the oxygen bar falls by 40 percent
export const Altitude: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const climb = easeIO(f, at('tibet', 0.35), at('metre', 0.6) + 0.6 * fps);
  const o2 = ease(f, at('oxygen', 0.75) - 20, at('oxygen', 0.75) + 0.8 * fps);
  const ridge = 'M 0 980 L 260 900 L 420 760 L 560 820 L 760 520 L 900 600 L 1080 330 L 1230 430 L 1400 380 L 1920 520 L 1920 1080 L 0 1080 Z';
  const path = 'M 120 950 L 420 760 L 760 520 L 1080 330';
  const pt = evolvePath(climb, path);
  const x = 120 + (1080 - 120) * climb, y = 950 + (330 - 950) * climb;
  return (
    <Frame zoom={[1, 1.04]}>
      <svg width={W} height={H}>
        <defs><linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#dfe6ec" /><stop offset=".35" stopColor="#5b6470" /><stop offset="1" stopColor="#1a1e24" /></linearGradient></defs>
        <path d={ridge} fill="url(#snow)" opacity={0.85} />
        <path d={path} stroke={MARI} strokeWidth={5} strokeDasharray="2 14" fill="none" strokeLinecap="round" {...pt} />
        <circle cx={x} cy={y} r={14} fill={MARI} />
        <line x1={1040} y1={330} x2={1260} y2={330} stroke="#fff" strokeOpacity={0.5 * climb} strokeWidth={2} strokeDasharray="8 8" />
        <rect x={1640} y={260} width={80} height={600} fill="none" stroke="#fff" strokeOpacity={0.6} strokeWidth={3} />
        <rect x={1646} y={266 + 588 * 0.4 * o2} width={68} height={588 * (1 - 0.4 * o2)} fill={BLUE} opacity={0.85} />
      </svg>
      <Label x={1270} y={300} a={climb} text="4000 metre" sub="Tibet" size={64} color="#fff" />
      <Label x={1600} y={880} a={1} text="Oxygen" size={48} color={BLUE} right />
      <Label x={1600} y={420} a={o2} text="−40%" size={90} color={MARI} right />
    </Frame>
  );
};

// the DNA ladder: about 2 in every 100 rungs glow marigold, Neanderthal
export const Dna: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  const scroll = f * 1.3, a = ease(f, 0, 0.8 * fps), lab = ease(f, at('hissa', 0.4), at('hissa', 0.4) + 0.6 * fps), you = ease(f, at('aapke', 0.8), at('aapke', 0.8) + 0.6 * fps);
  const rungs = Array.from({length: 100}, (_, i) => i);
  return (
    <Frame zoom={[1, 1.06]}>
      <svg width={W} height={H}>
        {rungs.map((i) => {
          const x = ((i * 22 - scroll) % 2200 + 2200) % 2200 - 140, ph = (x / 2200) * Math.PI * 6;
          const y1 = 540 + Math.sin(ph) * 150, y2 = 540 - Math.sin(ph) * 150, hot = i % 50 === 17;
          return <g key={i} opacity={a}><line x1={x} y1={y1} x2={x} y2={y2} stroke={hot ? MARI : INKW} strokeOpacity={hot ? 1 : 0.35} strokeWidth={hot ? 10 : 5} />
            <circle cx={x} cy={y1} r={7} fill={INKW} opacity={0.7} /><circle cx={x} cy={y2} r={7} fill={INKW} opacity={0.7} /></g>;
        })}
      </svg>
      <Label x={960} y={800} a={lab} text="Har 100 mein ~2 hissa: Neanderthal" size={64} color={MARI} center />
      <Label x={960} y={140} a={you} text="Aapke andar bhi" size={96} color="#fff" center />
    </Frame>
  );
};

// 17. only us: branches grow across the screen, the others go dark one by one, a thread of two runs into ours
const BR = [
  {d: 'M 300 960 C 360 760 420 620 520 470', label: 'Lucy jaise', x: 520, y: 430},
  {d: 'M 300 960 C 520 780 700 620 860 360', label: 'Homo erectus', x: 860, y: 320},
  {d: 'M 300 960 C 700 820 1000 600 1240 300', label: 'Neanderthal', x: 1240, y: 260, thread: true},
  {d: 'M 300 960 C 760 880 1150 700 1460 430', label: 'Denisovan', x: 1460, y: 390, thread: true},
  {d: 'M 300 960 C 760 960 1200 900 1560 760', label: 'Flores', x: 1560, y: 720},
  {d: 'M 300 960 C 820 920 1300 700 1760 560', label: 'Hum', x: 1760, y: 500, us: true},
];
export const EndingTree: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig(); const at = useWord(text);
  const grow = easeIO(f, 0, at('nikle', 0.3) + fps);
  const dark0 = at('mit', 0.85) - 2 * fps;
  return (
    <Frame zoom={[1, 1.04]} origin="30% 80%">
      <svg width={W} height={H}>
        {BR.map((b, i) => {
          const gone = b.us ? 0 : ease(f, dark0 + i * 8, dark0 + i * 8 + 0.8 * fps);
          return <path key={i} d={b.d} stroke={b.us ? MARI : INKW} strokeOpacity={b.us ? 1 : 0.8 - 0.65 * gone} strokeWidth={b.us ? 12 : 8} fill="none" strokeLinecap="round" {...evolvePath(grow, b.d)} />;
        })}
        {BR.filter((b) => b.thread).map((b, i) => {
          const th = `M ${b.x - 120} ${b.y + 160} C ${b.x} ${b.y + 300} 1500 640 1700 590`;
          const s0 = at('mile', 0.6);
          return <path key={i} d={th} stroke={BLUE} strokeWidth={3} strokeDasharray="4 10" fill="none" {...evolvePath(ease(f, s0, s0 + fps), th)} />;
        })}
      </svg>
      {BR.map((b, i) => {
        const gone = b.us ? 0 : ease(f, dark0 + i * 8, dark0 + i * 8 + 0.8 * fps);
        return <Label key={i} x={b.x} y={b.y - 40} a={grow * (b.us ? 1 : 1 - 0.75 * gone)} text={b.label} size={b.us ? 92 : 52} color={b.us ? MARI : '#fff'} center />;
      })}
    </Frame>
  );
};


// the four clues, each fading up on its own spoken word (soft fades: a fast rise of big text reads as a jump)
const CLUES = [{w: 'nakli', t: 'Nakli khopdi'}, {w: 'panjon', t: 'Panjon ke nishaan'}, {w: 'raakh', t: 'Raakh mein kadam'}, {w: 'bharat', t: 'Bharat ka raaz'}];
export const Clues: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  return (
    <Frame zoom={[1, 1.04]}>
      {CLUES.map((c, k) => {
        const s0 = at(c.w, k / 4), a = interpolate(f, [s0, s0 + 0.6 * fps], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        const x = k % 2 ? 1010 : 230, y = k < 2 ? 330 : 600;
        return (
          <div key={k} style={{position: 'absolute', left: x, top: y, opacity: a, transform: `scale(${0.96 + 0.04 * a})`, transformOrigin: 'left center'}}>
            <div style={K(40, '#cfc8b8')}>Saboot {k + 1}</div>
            <div style={{...K(96, k === 3 ? MARI : '#fff'), marginTop: 8}}>{c.t}</div>
          </div>
        );
      })}
    </Frame>
  );
};

// 18. the others fade out one by one on a time ribbon (from the English hits: Be Smart's bars). Part 1: the Flores people
// after ~50,000 years; part 2: the Neanderthals at ~40,000. The Denisovans' end is unknown, so their bar runs on dashed with
// a question mark instead of a date.
const X0 = 330, X1 = 1700, tx = (ka: number) => X0 + (100 - ka) / 100 * (X1 - X0);
const SPECIES = [
  {label: 'Denisovan', y: 330, end: 50, unknown: true, color: '#d9a35b'},
  {label: 'Flores', y: 470, end: 50, color: INKW},
  {label: 'Neanderthal', y: 610, end: 40, color: BLUE},
  {label: 'Hum', y: 750, end: 0, color: MARI, us: true},
];
export const Extinctions: React.FC<MP> = ({p = {}, text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  const part = p.part || 1;
  const grow = part === 1 ? easeIO(f, 0, 1.2 * fps) : 1;
  const goneF = part === 1 ? ease(f, at('nahi', 0.6), at('nahi', 0.6) + 0.8 * fps) : 1;
  const goneN = part === 2 ? ease(f, at('gayab', 0.85), at('gayab', 0.85) + 0.8 * fps) : 0;
  const gone = (lab: string) => (lab === 'Flores' ? goneF : lab === 'Neanderthal' ? goneN : 0);
  return (
    <Frame zoom={[1, 1.03]}>
      <svg width={W} height={H}>
        <line x1={X0} y1={880} x2={X1} y2={880} stroke="#fff" strokeOpacity={0.35} strokeWidth={2} />
        {[100, 75, 50, 25, 0].map((ka) => <line key={ka} x1={tx(ka)} y1={870} x2={tx(ka)} y2={890} stroke="#fff" strokeOpacity={0.4} strokeWidth={2} />)}
        {SPECIES.map((sp) => {
          const g = gone(sp.label), xe = tx(sp.end);
          const solidEnd = X0 + (xe - X0) * grow;
          return <g key={sp.label}>
            <line x1={X0} y1={sp.y} x2={solidEnd} y2={sp.y} stroke={sp.color} strokeWidth={sp.us ? 22 : 16} strokeLinecap="round" opacity={sp.us ? 1 : 0.9 - 0.6 * g} />
            {sp.unknown && grow > 0.99 && <line x1={xe + 18} y1={sp.y} x2={tx(25)} y2={sp.y} stroke={sp.color} strokeWidth={8} strokeDasharray="6 16" opacity={0.6} />}
            {!sp.us && !sp.unknown && g > 0 && <line x1={xe} y1={sp.y - 34} x2={xe} y2={sp.y + 34} stroke="#fff" strokeOpacity={0.8 * g} strokeWidth={3} />}
          </g>;
        })}
      </svg>
      {SPECIES.map((sp) => <Label key={sp.label} x={X0 - 40} y={sp.y - 30} a={1 - 0.6 * gone(sp.label)} text={sp.label} size={sp.us ? 64 : 54} color={sp.us ? MARI : '#fff'} right />)}
      <Label x={tx(25) + 30} y={300} a={grow} text="?" size={70} color="#d9a35b" />
      <Label x={tx(50)} y={500} a={goneF} text="~50,000 saal" size={44} color="#fff" center />
      {part === 2 && <Label x={tx(40)} y={640} a={goneN} text="~40,000 saal" size={44} color="#fff" center />}
      <Label x={X0} y={910} a={1} text="1 lakh saal pehle" size={40} color="#cfc8b8" />
      <Label x={X1} y={910} a={1} text="Aaj" size={40} color="#cfc8b8" right />
    </Frame>
  );
};

// 19. a new kind of human known only from DNA: a dark silhouette, no face (nobody knows their face; from PBS Eons)
const FIGURE = 'M -52 -330 a 52 62 0 1 0 104 0 a 52 62 0 1 0 -104 0 Z ' +
  'M -26 -268 L -24 -248 C -60 -244 -120 -236 -150 -210 C -172 -190 -176 -150 -180 -100 L -196 60 C -198 80 -172 86 -168 66 L -146 -80 ' +
  'L -140 -40 C -134 20 -128 60 -120 100 L -112 420 C -110 444 -76 446 -74 422 L -30 150 L 30 150 L 74 422 C 76 446 110 444 112 420 ' +
  'L 120 100 C 128 60 134 20 140 -40 L 146 -80 L 168 66 C 172 86 198 80 196 60 L 180 -100 C 176 -150 172 -190 150 -210 ' +
  'C 120 -236 60 -244 24 -248 L 26 -268 Z';
export const Silhouette: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  const fig = ease(f, 0, 1.2 * fps);
  const q = ease(f, at('naam', 0.35), at('naam', 0.35) + 0.8 * fps);
  const lab = ease(f, at('nayi', 0.6), at('nayi', 0.6) + 0.7 * fps);
  const dna = ease(f, at('dna', 0.8), at('dna', 0.8) + 0.7 * fps);
  return (
    <Frame zoom={[1, 1.05]} origin="60% 50%">
      <svg width={W} height={H}>
        <defs>
          <radialGradient id="cave"><stop offset="0" stopColor="#3a3226" stopOpacity=".9" /><stop offset="1" stopColor="#07090c" stopOpacity="0" /></radialGradient>
          <radialGradient id="backlight" cx=".5" cy=".38"><stop offset="0" stopColor="#d9a35b" stopOpacity=".55" /><stop offset=".45" stopColor="#d9a35b" stopOpacity=".14" /><stop offset="1" stopColor="#d9a35b" stopOpacity="0" /></radialGradient>
        </defs>
        <ellipse cx={1240} cy={540} rx={620} ry={520} fill="url(#cave)" opacity={fig} />
        <ellipse cx={1240} cy={420} rx={330} ry={380} fill="url(#backlight)" opacity={fig} />
        <g transform="translate(1240 590) scale(1.15)" opacity={fig}>
          <path d={FIGURE} fill="#020203" stroke="#d9a35b" strokeOpacity={0.3} strokeWidth={2} />
        </g>
      </svg>
      <Label x={1240} y={145} a={q} text="?" size={96} color="#d9a35b" center />
      <Label x={170} y={380} a={lab} text="Ek nayi jaati" size={96} color="#fff" />
      <Label x={170} y={500} a={dna} text="Sirf DNA se pehchaani gayi" sub="Chehra aaj tak koi nahi jaanta" size={56} color={MARI} />
    </Frame>
  );
};

// 20. what their DNA does in you: a strand with two stretches lighting up as they are named (immunity; skin and hair)
export const Genes: React.FC<MP> = ({text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  const a = ease(f, 0, 0.8 * fps), imm = ease(f, at('immunity', 0.35), at('immunity', 0.35) + 0.7 * fps), skin = ease(f, at('tvacha', 0.75), at('tvacha', 0.75) + 0.7 * fps);
  const rungs = Array.from({length: 64}, (_, i) => i);
  return (
    <Frame zoom={[1, 1.04]}>
      <svg width={W} height={H}>
        {rungs.map((i) => {
          const x = 160 + i * 25, ph = i / 64 * Math.PI * 4, y1 = 560 + Math.sin(ph) * 120, y2 = 560 - Math.sin(ph) * 120;
          const isI = i >= 12 && i < 20, isS = i >= 42 && i < 50;
          const lit = (isI && imm > 0) || (isS && skin > 0);
          const c = isI && imm > 0 ? BLUE : isS && skin > 0 ? MARI : INKW, o = isI ? 0.35 + 0.65 * imm : isS ? 0.35 + 0.65 * skin : 0.3;
          return <line key={i} x1={x} y1={y1} x2={x} y2={y2} stroke={c} strokeOpacity={o * a} strokeWidth={lit ? 9 : 5} />;
        })}
      </svg>
      <Label x={160 + 16 * 25} y={300} a={imm} text="Immunity" sub="bacteria aur fungus se pehli ladaai" size={66} color={BLUE} center />
      <Label x={160 + 46 * 25} y={760} a={skin} text="Tvacha aur baal" size={66} color={MARI} center />
      <Label x={960} y={150} a={a} text="Unka hissa, aapke andar" size={56} color="#fff" center />
    </Frame>
  );
};

// 21. the Covid risk stretch: part 1 a chromosome with one stretch from the Neanderthals; part 2 how many carry it
const COVID = [{w: 'europe', label: 'Europe', v: 16}, {w: 'dakshin', label: 'Dakshin Asia', v: 50}, {w: 'bangladesh', label: 'Bangladesh', v: 63}];
export const CovidBars: React.FC<MP> = ({p = {}, text = ''}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const at = useWord(text);
  if ((p.part || 1) === 1) {
    const a = ease(f, 0, 0.8 * fps), seg = ease(f, at('neanderthals', 0.8), at('neanderthals', 0.8) + 0.7 * fps), risk = ease(f, at('covid', 0.4), at('covid', 0.4) + 0.7 * fps);
    return (
      <Frame zoom={[1, 1.04]}>
        <svg width={W} height={H}>
          <rect x={260} y={500} width={1400} height={90} rx={45} fill="#151a20" stroke={INKW} strokeOpacity={0.5} strokeWidth={3} opacity={a} />
          <rect x={1060} y={500} width={150} height={90} fill={MARI} opacity={seg} />
        </svg>
        <Label x={260} y={420} a={a} text="Chromosome 3" size={48} color="#cfc8b8" />
        <Label x={960} y={240} a={risk} text="Covid ka sabse bada genetic khatra" size={72} color="#fff" center />
        <Label x={1135} y={630} a={seg} text="Neanderthals se aaya" size={60} color={MARI} center />
      </Frame>
    );
  }
  const grows = COVID.map((c, k) => ease(f, at(c.w, 0.2 + 0.3 * k), at(c.w, 0.2 + 0.3 * k) + 0.9 * fps));
  return (
    <Frame zoom={[1, 1.03]}>
      <Label x={960} y={130} a={ease(f, 0, 0.6 * fps)} text="Yeh tukda kitne logon mein" sub="sau mein se, kam se kam ek copy" size={64} color="#fff" center />
      <svg width={W} height={H}>
        {COVID.map((c, k) => <rect key={k} x={420 + k * 430} y={900 - 7.5 * c.v * grows[k]} width={240} height={7.5 * c.v * grows[k]} fill={k ? MARI : BLUE} opacity={k ? 0.95 : 0.85} />)}
      </svg>
      {COVID.map((c, k) => (
        <React.Fragment key={k}>
          <Label x={540 + k * 430} y={900 - 7.5 * c.v - 110} a={grows[k]} text={`${c.v}`} size={96} color="#fff" center />
          <Label x={540 + k * 430} y={930} a={grows[k]} text={c.label} size={48} color="#cfc8b8" center />
        </React.Fragment>
      ))}
    </Frame>
  );
};

export const MOTION_TYPES: Record<string, React.FC<MP>> = {
  fourHumans: FourHumans, route: RouteScene, tobaAsh: TobaAsh, piltdown: Piltdown, treeSplit: TreeSplit, lucy40: Lucy40,
  footprints: Footprints, layers: Layers, clues: Clues, braid: Braid, dennyLines: DennyLines, altitude: Altitude, dna: Dna, endingTree: EndingTree,
  extinctions: Extinctions, silhouette: Silhouette, genes: Genes, covidBars: CovidBars,
};
