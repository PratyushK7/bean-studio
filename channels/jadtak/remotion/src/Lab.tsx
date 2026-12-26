import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';

// Style lab (21 Dec 2026): the owner found the cards "boring, not clean, nothing special". Three new directions, each showing
// the same six real cards from the shaadi video, so the owner compares looks, not content:
//   gazetteer  the card is a page of the record itself: ink serif on paper, one red ink, the picture as a mounted print
//   cinema     the sharp picture stays, a dark side, big condensed type (Khand, as on the thumbnails), white and marigold
//   aipan      Kumaoni Aipan: white rice-paste line art drawing itself on a geru-red ground
// One motion language for all three: expo ease-out, mask rises, lines that draw; no blur, no rays, no dust.

export const LAB_LEN = 105;
const SLUG = 'pahad-ki-shaadi-100-saal-pehle';
type C = React.FC<{p: any; bg: string}>;

export const SAMPLES: {type: string; p: any; bg: string}[] = [
  {type: 'figure', p: {num: 100, unit: 'ladkiyan, har saal', sub: 'Garhwal ki do pattiyan, 1910'}, bg: 'frames__w55'},
  {type: 'quote', p: {text: 'Patniyan hamesha khareedi jaati hain, kuch sabse oonchi jaatiyon ko chhod kar.', label: 'Anuvaad', source: 'British Garhwal: A Gazetteer, 1910'}, bg: 'frames__w11'},
  {type: 'stamp', p: {kicker: 'Sarkari record', text: 'Naam nahi, sirf keemat'}, bg: 'frames__w04'},
  {type: 'split', p: {left: ['Ameer ghar', 'Kanyadaan aur dahej'], right: ['Baaki pahad', 'Ladke wale keemat dete']}, bg: 'frames__w21'},
  {type: 'question', p: {text: 'Shaadi ya sauda?'}, bg: 'frames__w43'},
  {type: 'date', p: {big: '1910', sub: 'Garhwal ka ek pahadi gaon'}, bg: 'frames__w05'},
];

// ---------- shared motion ----------
const E = Easing.bezier(0.16, 1, 0.3, 1);
const pr = (f: number, a: number, len = 22) => interpolate(f, [a, a + len], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: E});
const useP = (a: number, len = 22) => pr(useCurrentFrame(), a, len);

// a line rises out of a mask
const Rise: React.FC<{d: number; children: React.ReactNode; style?: React.CSSProperties}> = ({d, children, style}) => {
  const s = useP(d, 26);
  return <div style={{overflow: 'hidden', padding: '0.14em 0', margin: '-0.14em 0', ...style}}><div style={{transform: `translateY(${(1 - s) * 115}%)`}}>{children}</div></div>;
};
// words come in one after another, as if read
const Read: React.FC<{text: string; d: number; step?: number; gap?: number; color?: (w: string) => string | undefined}> = ({text, d, step = 2, gap = 0.26, color}) => {
  const f = useCurrentFrame();
  return <>{text.split(' ').map((w, k) => {
    const s = pr(f, d + k * step, 12);
    return <span key={k} style={{display: 'inline-block', opacity: s, transform: `translateY(${(1 - s) * 0.18}em)`, marginRight: `${gap}em`, color: color?.(w)}}>{w}</span>;
  })}</>;
};
// a count whose digits sit in fixed cells, so nothing slides
const Count: React.FC<{num: number; d: number; cell?: number}> = ({num, d, cell = 0.6}) => {
  const f = useCurrentFrame();
  const v = interpolate(f, [d, d + 42], [0, num], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <>{[...Math.round(v).toLocaleString('en-IN')].map((ch, i) => /\d/.test(ch)
    ? <span key={i} style={{display: 'inline-block', width: `${cell}em`, textAlign: 'center'}}>{ch}</span> : <span key={i}>{ch}</span>)}</>;
};
const Bar: React.FC<{d: number; w: number | string; h?: number; color: string; vertical?: boolean; style?: React.CSSProperties}> = ({d, w, h = 4, color, vertical, style}) => {
  const s = useP(d, 28);
  return <div style={{width: vertical ? h : w, height: vertical ? w : h, background: color, transform: vertical ? `scaleY(${s})` : `scaleX(${s})`, transformOrigin: vertical ? 'top' : 'left', ...style}} />;
};
const Photo: React.FC<{bg: string; style?: React.CSSProperties; imgStyle?: React.CSSProperties}> = ({bg, style, imgStyle}) => {
  const f = useCurrentFrame();
  return <div style={{overflow: 'hidden', ...style}}><Img src={staticFile(`${SLUG}/frames/${bg}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.03 + 0.05 * f / LAB_LEN})`, ...imgStyle}} /></div>;
};
const fit = (text: string, max: number, width: number, em = 0.52) => Math.min(max, Math.floor(width / (text.length * em)));

// ======================= A. GAZETTEER =======================
const INK = '#1f1812', RED = '#a3241b', MUTE = '#6e5d4a';
const Page: React.FC<{children: React.ReactNode; ledger?: boolean}> = ({children, ledger}) => (
  <AbsoluteFill style={{background: '#efe5cf', color: INK}}>
    <Img src={staticFile('paper.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', opacity: 0.6, mixBlendMode: 'multiply'}} />
    {ledger && <AbsoluteFill style={{background: `repeating-linear-gradient(180deg, transparent 0 70px, ${INK}14 70px 72px)`}} />}
    {ledger && <><div style={{position: 'absolute', left: 190, top: 0, bottom: 0, width: 2, background: `${RED}55`}} /><div style={{position: 'absolute', left: 198, top: 0, bottom: 0, width: 2, background: `${RED}55`}} /></>}
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 90% 85% at 50% 50%, transparent 62%, rgba(70,45,20,.28) 100%)'}} />
    <div style={{position: 'absolute', inset: 50, border: `2px solid ${INK}30`}} />
    <div style={{position: 'absolute', inset: 60, border: `1px solid ${INK}20`}} />
    {children}
  </AbsoluteFill>
);
const Caps: React.FC<{children: React.ReactNode; color?: string; style?: React.CSSProperties}> = ({children, color = RED, style}) => (
  <div style={{fontFamily: 'Mukta', fontSize: 30, letterSpacing: '0.2em', textTransform: 'uppercase', color, ...style}}>{children}</div>
);
const Print: React.FC<{bg: string; d: number; style: React.CSSProperties}> = ({bg, d, style}) => {
  const s = useP(d, 34);
  return <div style={{position: 'absolute', background: '#fbf7ee', padding: 16, boxShadow: '0 30px 60px rgba(40,25,10,.35), 0 2px 6px rgba(40,25,10,.3)',
    transform: `translateY(${(1 - s) * 80}px) rotate(${1.8 + (1 - s) * 3}deg)`, opacity: Math.min(1, s * 1.5), ...style}}>
    <Photo bg={bg} style={{width: '100%', height: '100%'}} imgStyle={{filter: 'sepia(.25) contrast(1.05)'}} />
  </div>;
};

const G: Record<string, C> = {
  figure: ({p, bg}) => (
    <Page>
      <AbsoluteFill style={{padding: '0 150px', justifyContent: 'center'}}>
        <div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: 300, lineHeight: 1}}><Count num={p.num} d={4} /></div>
        <Bar d={20} w={560} h={6} color={RED} style={{margin: '30px 0 34px'}} />
        <Rise d={14}><div style={{fontFamily: 'Eczar', fontWeight: 600, fontSize: 88}}>{p.unit}</div></Rise>
        <Rise d={26} style={{marginTop: 34}}><Caps color={MUTE}>{p.sub}</Caps></Rise>
      </AbsoluteFill>
      <Print bg={bg} d={8} style={{left: 1150, top: 190, width: 600, height: 700}} />
    </Page>
  ),
  quote: ({p}) => {
    const s = useP(0, 30);
    return (
      <Page>
        <AbsoluteFill style={{padding: '0 230px', justifyContent: 'center'}}>
          <div style={{position: 'absolute', left: 120, top: 250, fontFamily: 'Eczar', fontWeight: 800, fontSize: 340, lineHeight: 1, color: RED, opacity: 0.9 * s}}>“</div>
          <div style={{fontFamily: 'Eczar', fontWeight: 500, fontSize: 74, lineHeight: 1.32, maxWidth: 1420}}><Read text={p.text} d={6} /></div>
          <div style={{display: 'flex', alignItems: 'center', gap: 26, marginTop: 56}}>
            <Bar d={34} w={90} h={4} color={RED} />
            <Rise d={36}><Caps color={MUTE}>{p.source}</Caps></Rise>
            <Rise d={42}><Caps style={{border: `2px solid ${RED}`, padding: '4px 14px 0', fontSize: 24}}>{p.label}</Caps></Rise>
          </div>
        </AbsoluteFill>
      </Page>
    );
  },
  stamp: ({p}) => {
    const f = useCurrentFrame(); const s = pr(f, 10, 9);
    const fs = fit(p.text, 140, 1400);
    return (
      <Page ledger>
        <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
          <Rise d={0}><Caps style={{fontSize: 34, marginBottom: 60}}>{p.kicker}</Caps></Rise>
          <div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: fs, color: RED, border: `10px double ${RED}`, padding: '18px 54px 6px', whiteSpace: 'nowrap',
            transform: `rotate(-4deg) scale(${1.7 - 0.7 * s})`, opacity: s, mixBlendMode: 'multiply'}}>{p.text}</div>
        </AbsoluteFill>
      </Page>
    );
  },
  split: ({p}) => (
    <Page>
      <AbsoluteFill style={{flexDirection: 'row', alignItems: 'center', padding: '0 150px'}}>
        {[p.left, p.right].map((c: string[], k: number) => (
          <div key={k} style={{flex: 1, paddingLeft: k ? 90 : 0}}>
            <Rise d={10 + k * 12}><div style={{fontFamily: 'Eczar', fontWeight: 700, fontSize: 116, lineHeight: 1.05, color: k ? RED : INK}}>{c[0]}</div></Rise>
            <Rise d={16 + k * 12} style={{marginTop: 24}}><div style={{fontFamily: 'Mukta', fontSize: 48, color: MUTE}}>{c[1]}</div></Rise>
          </div>
        ))}
        <Bar d={4} w={520} h={3} vertical color={`${INK}55`} style={{position: 'absolute', left: 960, top: 280}} />
      </AbsoluteFill>
    </Page>
  ),
  question: ({p}) => (
    <Page>
      <AbsoluteFill style={{padding: '0 200px', justifyContent: 'center'}}>
        <div style={{fontFamily: 'Eczar', fontWeight: 700, fontSize: 170, lineHeight: 1.1}}><Read text={p.text} d={4} step={5} color={(w) => (w.includes('?') ? RED : undefined)} /></div>
        <Bar d={24} w={300} h={6} color={RED} style={{marginTop: 40}} />
      </AbsoluteFill>
    </Page>
  ),
  date: ({p}) => {
    const f = useCurrentFrame(); const yr = +p.big; const s = pr(f, 26, 26);
    const x = (y: number) => 160 + (y - 1860) / 100 * 1600;
    return (
      <Page>
        <AbsoluteFill style={{padding: '0 160px', justifyContent: 'center'}}>
          <Rise d={2}><div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: 360, lineHeight: 1}}>{p.big}</div></Rise>
          <Rise d={14} style={{marginTop: 10}}><Caps color={MUTE} style={{fontSize: 36}}>{p.sub}</Caps></Rise>
        </AbsoluteFill>
        <svg width={1920} height={200} style={{position: 'absolute', left: 0, top: 800}}>
          <line x1={160} x2={160 + 1600 * pr(f, 8, 40)} y1={60} y2={60} stroke={INK} strokeWidth={3} />
          {Array.from({length: 21}, (_, k) => 1860 + k * 5).map((y, k) => (
            <line key={y} x1={x(y)} x2={x(y)} y1={60} y2={60 - (y % 50 === 0 ? 34 : y % 10 === 0 ? 22 : 12) * pr(f, 10 + k, 12)} stroke={INK} strokeWidth={y % 10 === 0 ? 3 : 2} />
          ))}
          {[1860, 1900, 1950].map((y) => <text key={y} x={x(y)} y={110} fill={MUTE} fontFamily="Mukta" fontSize={30} textAnchor="middle" opacity={pr(f, 30, 20)}>{y}</text>)}
          <circle cx={x(yr)} cy={60} r={16 * s} fill={RED} />
          <line x1={x(yr)} x2={x(yr)} y1={60} y2={60 - 70 * s} stroke={RED} strokeWidth={5} />
        </svg>
      </Page>
    );
  },
};

// ======================= B. CINEMA =======================
const MARI = '#FFB627';
const Scene: React.FC<{bg: string; children: React.ReactNode; dim?: number}> = ({bg, children, dim = 0}) => (
  <AbsoluteFill style={{background: '#000', color: '#fff'}}>
    <Photo bg={bg} style={{position: 'absolute', inset: 0}} />
    <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,.9) 0%, rgba(0,0,0,.78) 36%, rgba(0,0,0,.25) 72%, rgba(0,0,0,.1) 100%)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,.6) 0%, transparent 35%)'}} />
    {dim > 0 && <AbsoluteFill style={{background: `rgba(0,0,0,${dim})`}} />}
    {children}
  </AbsoluteFill>
);
const Tag: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div style={{fontFamily: 'Mukta', fontSize: 30, letterSpacing: '0.22em', textTransform: 'uppercase', color: MARI, ...style}}>{children}</div>
);
const K = {fontFamily: 'Khand', fontWeight: 700 as const, lineHeight: 0.95};
const Left: React.FC<{children: React.ReactNode}> = ({children}) => <AbsoluteFill style={{padding: '0 150px', justifyContent: 'center'}}>{children}</AbsoluteFill>;

const Cn: Record<string, C> = {
  figure: ({p, bg}) => (
    <Scene bg={bg}>
      <Left>
        <div style={{...K, fontSize: 330}}><Count num={p.num} d={4} cell={0.44} /></div>
        <Rise d={12}><div style={{...K, fontSize: 120, color: MARI}}>{p.unit}</div></Rise>
        <div style={{display: 'flex', alignItems: 'center', gap: 22, marginTop: 40}}>
          <Bar d={22} w={60} h={6} color={MARI} />
          <Rise d={24}><div style={{fontFamily: 'Mukta', fontSize: 40, opacity: 0.85}}>{p.sub}</div></Rise>
        </div>
      </Left>
    </Scene>
  ),
  quote: ({p, bg}) => (
    <Scene bg={bg} dim={0.15}>
      <Left>
        <div style={{display: 'flex', gap: 50}}>
          <Bar d={0} w={420} h={8} vertical color={MARI} />
          <div>
            <Rise d={2}><Tag style={{marginBottom: 30}}>{p.label}</Tag></Rise>
            <div style={{fontFamily: 'Mukta', fontSize: 70, lineHeight: 1.3, maxWidth: 1340}}><Read text={p.text} d={6} /></div>
            <Rise d={36} style={{marginTop: 40}}><Tag style={{color: 'rgba(255,255,255,.7)'}}>{p.source}</Tag></Rise>
          </div>
        </div>
      </Left>
    </Scene>
  ),
  stamp: ({p, bg}) => {
    const [a, b] = p.text.includes(',') ? [p.text.split(',')[0] + ',', p.text.split(',').slice(1).join(',').trim()] : [p.text, ''];
    return (
      <Scene bg={bg}>
        <Left>
          <Rise d={0}><Tag style={{marginBottom: 26}}>{p.kicker}</Tag></Rise>
          <Rise d={4}><div style={{...K, fontSize: 200}}>{a}</div></Rise>
          {b && <Rise d={12}><div style={{...K, fontSize: 200, color: MARI}}>{b}</div></Rise>}
        </Left>
      </Scene>
    );
  },
  split: ({p, bg}) => (
    <Scene bg={bg} dim={0.45}>
      <AbsoluteFill style={{flexDirection: 'row', alignItems: 'center', padding: '0 150px'}}>
        {[p.left, p.right].map((c: string[], k: number) => (
          <div key={k} style={{flex: 1, paddingLeft: k ? 100 : 0}}>
            <Rise d={6 + k * 12}><div style={{...K, fontSize: 150, color: k ? MARI : '#fff'}}>{c[0]}</div></Rise>
            <Rise d={14 + k * 12} style={{marginTop: 20}}><div style={{fontFamily: 'Mukta', fontSize: 46, opacity: 0.85}}>{c[1]}</div></Rise>
          </div>
        ))}
        <Bar d={2} w={440} h={3} vertical color="rgba(255,255,255,.35)" style={{position: 'absolute', left: 960, top: 320}} />
      </AbsoluteFill>
    </Scene>
  ),
  question: ({p, bg}) => {
    const f = useCurrentFrame();
    return (
      <Scene bg={bg} dim={0.2}>
        <Left>
          <div style={{...K, fontSize: 230, transform: `scale(${1 + 0.03 * f / LAB_LEN})`, transformOrigin: 'left center'}}>
            <Read text={p.text} d={2} step={5} gap={0.18} color={(w) => (w.includes('?') ? MARI : undefined)} />
          </div>
        </Left>
      </Scene>
    );
  },
  date: ({p, bg}) => (
    <Scene bg={bg}>
      <Left>
        <Rise d={2}><div style={{...K, fontSize: 420, lineHeight: 0.85}}>{p.big}</div></Rise>
        <Bar d={16} w={520} h={8} color={MARI} style={{margin: '36px 0 30px'}} />
        <Rise d={20}><div style={{fontFamily: 'Mukta', fontSize: 50, opacity: 0.9}}>{p.sub}</div></Rise>
      </Left>
    </Scene>
  ),
};

// ======================= C. AIPAN =======================
const GERU = '#8B2D1B', RICE = '#F6EFE3', HALDI = '#EDBB4F';
const Wall: React.FC<{children: React.ReactNode; bands?: boolean}> = ({children, bands = true}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse 80% 75% at 45% 45%, #A63B24 0%, ${GERU} 55%, #5E1A0F 100%)`, color: RICE}}>
    <Img src={staticFile('paper.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', opacity: 0.35, mixBlendMode: 'multiply'}} />
    {bands && <><Band y={60} d={0} /><Band y={1020} d={4} /></>}
    {children}
  </AbsoluteFill>
);
// a border band: two rice lines with a row of dots between, drawn left to right
const Band: React.FC<{y: number; d: number; x0?: number; x1?: number}> = ({y, d, x0 = 60, x1 = 1860}) => {
  const f = useCurrentFrame(); const s = pr(f, d, 40); const n = Math.floor((x1 - x0) / 26);
  return (
    <svg width={1920} height={60} style={{position: 'absolute', left: 0, top: y - 30}}>
      <line x1={x0} x2={x0 + (x1 - x0) * s} y1={14} y2={14} stroke={RICE} strokeWidth={4} strokeLinecap="round" />
      <line x1={x0} x2={x0 + (x1 - x0) * s} y1={46} y2={46} stroke={RICE} strokeWidth={4} strokeLinecap="round" />
      {Array.from({length: n + 1}, (_, k) => <circle key={k} cx={x0 + k * 26} cy={30} r={4.5} fill={RICE} opacity={pr(f, d + 4 + k * 0.5, 6)} />)}
    </svg>
  );
};
// the chowki lotus: eight petals inside rings of dots, drawn on
const Lotus: React.FC<{cx: number; cy: number; r: number; d: number; opacity?: number; spin?: boolean}> = ({cx, cy, r, d, opacity = 1, spin}) => {
  const f = useCurrentFrame(); const s = pr(f, d, 45);
  const petals = Array.from({length: 8}, (_, k) => {
    const a = (k / 8) * Math.PI * 2, w = 0.38;
    const P = (ang: number, rad: number) => `${cx + Math.cos(ang) * rad} ${cy + Math.sin(ang) * rad}`;
    return `M ${P(a, r * 0.22)} Q ${P(a - w, r * 0.62)} ${P(a, r)} Q ${P(a + w, r * 0.62)} ${P(a, r * 0.22)}`;
  });
  const ring = (rad: number, n: number, dd: number) => Array.from({length: n}, (_, k) => {
    const a = (k / n) * Math.PI * 2;
    return <circle key={`${rad}-${k}`} cx={cx + Math.cos(a) * rad} cy={cy + Math.sin(a) * rad} r={5} fill={RICE} opacity={pr(f, d + dd + k * 0.4, 6)} />;
  });
  return (
    <svg width={1920} height={1080} style={{position: 'absolute', inset: 0, opacity, transform: spin ? `rotate(${f * 0.08}deg)` : undefined, transformOrigin: `${cx}px ${cy}px`}}>
      {petals.map((dpath, k) => <path key={k} d={dpath} fill="none" stroke={RICE} strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - s} />)}
      <circle cx={cx} cy={cy} r={r * 0.14} fill="none" stroke={RICE} strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - s} />
      <circle cx={cx} cy={cy} r={r * 1.12} fill="none" stroke={RICE} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - s} />
      {ring(r * 1.24, 48, 10)}
      <circle cx={cx} cy={cy} r={r * 1.36} fill="none" stroke={RICE} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - pr(f, d + 14, 45)} />
    </svg>
  );
};
const AT: React.CSSProperties = {fontFamily: 'Mukta', fontSize: 30, letterSpacing: '0.2em', textTransform: 'uppercase', color: HALDI};

const Ai: Record<string, C> = {
  figure: ({p, bg}) => {
    const s = useP(10, 34);
    return (
      <Wall>
        <AbsoluteFill style={{padding: '0 150px', justifyContent: 'center'}}>
          <div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: 300, lineHeight: 1}}><Count num={p.num} d={4} /></div>
          <Rise d={12} style={{marginTop: 20}}><div style={{fontFamily: 'Eczar', fontWeight: 600, fontSize: 86, color: HALDI}}>{p.unit}</div></Rise>
          <Rise d={24} style={{marginTop: 34}}><div style={AT}>{p.sub}</div></Rise>
        </AbsoluteFill>
        <Lotus cx={1420} cy={540} r={300} d={0} opacity={0.95} />
        <div style={{position: 'absolute', left: 1420 - 290, top: 540 - 290, width: 580, height: 580, borderRadius: '50%', overflow: 'hidden', opacity: s, transform: `scale(${0.9 + 0.1 * s})`, border: `8px solid ${RICE}`}}>
          <Photo bg={bg} style={{width: '100%', height: '100%'}} />
        </div>
      </Wall>
    );
  },
  quote: ({p}) => {
    const f = useCurrentFrame(); const s = pr(f, 0, 40);
    return (
      <Wall bands={false}>
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
          <rect x={150} y={170} width={1620} height={740} rx={6} fill="none" stroke={RICE} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - s} />
          <rect x={172} y={192} width={1576} height={696} rx={4} fill="none" stroke={RICE} strokeWidth={2} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - pr(f, 8, 40)} />
          {Array.from({length: 61}, (_, k) => <circle key={k} cx={180 + k * 26.3} cy={150} r={4} fill={RICE} opacity={pr(f, 10 + k * 0.4, 6)} />)}
          {Array.from({length: 61}, (_, k) => <circle key={`b${k}`} cx={180 + k * 26.3} cy={930} r={4} fill={RICE} opacity={pr(f, 10 + k * 0.4, 6)} />)}
        </svg>
        <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '0 280px'}}>
          <Rise d={4}><div style={{...AT, marginBottom: 34}}>{p.label}</div></Rise>
          <div style={{fontFamily: 'Eczar', fontWeight: 500, fontSize: 74, lineHeight: 1.3}}><Read text={p.text} d={8} /></div>
          <Rise d={38} style={{marginTop: 44}}><div style={{...AT, color: RICE, opacity: 0.8}}>{p.source}</div></Rise>
        </AbsoluteFill>
      </Wall>
    );
  },
  stamp: ({p}) => (
    <Wall>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', textAlign: 'center'}}>
        <Rise d={0}><div style={{...AT, marginBottom: 40}}>{p.kicker}</div></Rise>
        <Rise d={6}><div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: fit(p.text, 150, 1500)}}>{p.text}</div></Rise>
      </AbsoluteFill>
      <Band y={330} d={10} x0={560} x1={1360} />
      <Band y={750} d={14} x0={560} x1={1360} />
    </Wall>
  ),
  split: ({p}) => {
    const f = useCurrentFrame();
    return (
      <Wall>
        <AbsoluteFill style={{flexDirection: 'row', alignItems: 'center', padding: '0 170px'}}>
          {[p.left, p.right].map((c: string[], k: number) => (
            <div key={k} style={{flex: 1, paddingLeft: k ? 120 : 0}}>
              <Rise d={8 + k * 12}><div style={{fontFamily: 'Eczar', fontWeight: 700, fontSize: 112, lineHeight: 1.05, color: k ? HALDI : RICE}}>{c[0]}</div></Rise>
              <Rise d={16 + k * 12} style={{marginTop: 22}}><div style={{fontFamily: 'Mukta', fontSize: 46, opacity: 0.9}}>{c[1]}</div></Rise>
            </div>
          ))}
        </AbsoluteFill>
        {/* basant dhara: three rice lines down the middle, dots between */}
        <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
          {[-24, 0, 24].map((dx) => <line key={dx} x1={960 + dx} x2={960 + dx} y1={200} y2={200 + 680 * pr(f, 2, 40)} stroke={RICE} strokeWidth={dx ? 3 : 4} />)}
          {Array.from({length: 26}, (_, k) => [-12, 12].map((dx) => <circle key={`${k}${dx}`} cx={960 + dx} cy={214 + k * 26} r={3.5} fill={RICE} opacity={pr(f, 6 + k, 6)} />))}
        </svg>
      </Wall>
    );
  },
  question: ({p}) => (
    <Wall>
      <Lotus cx={960} cy={540} r={330} d={0} opacity={0.22} spin />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
        <div style={{fontFamily: 'Eczar', fontWeight: 700, fontSize: 180}}><Read text={p.text} d={8} step={5} color={(w) => (w.includes('?') ? HALDI : undefined)} /></div>
      </AbsoluteFill>
    </Wall>
  ),
  date: ({p}) => (
    <Wall>
      <Lotus cx={960} cy={500} r={250} d={0} opacity={0.16} />
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center'}}>
        <Rise d={8}><div style={{fontFamily: 'Eczar', fontWeight: 800, fontSize: 300, lineHeight: 1, marginTop: -60}}>{p.big}</div></Rise>
        <Rise d={22} style={{marginTop: 150}}><div style={{...AT, fontSize: 38}}>{p.sub}</div></Rise>
      </AbsoluteFill>
    </Wall>
  ),
};

const LOOKS: Record<string, Record<string, C>> = {gazetteer: G, cinema: Cn, aipan: Ai};

export const Lab: React.FC<{look: string}> = ({look}) => (
  <AbsoluteFill style={{background: '#000'}}>
    {SAMPLES.map((s, k) => {
      const Card = LOOKS[look][s.type];
      return <Sequence key={k} from={k * LAB_LEN} durationInFrames={LAB_LEN}><Card p={s.p} bg={s.bg} /></Sequence>;
    })}
  </AbsoluteFill>
);
