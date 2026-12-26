import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {CREAM, FONT_BODY, FONT_HEAD, Grade, INK} from './theme';

type P = {p: any; g: Grade; seed: number; slug?: string};

const useSpring = (delay = 0, damping = 18) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: {damping, mass: 0.8}});
};
// the paper texture as an image Remotion waits for; a CSS background-image is not awaited, so a frame could render without it
const PaperTex: React.FC = () => <Img src={staticFile('paper.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', zIndex: -1}} />;
const rise = (s: number, d = 40) => ({opacity: s, transform: `translateY(${(1 - s) * d}px)`});

// words arrive one after another (Devanagari stays shaped: whole words only)
const Words: React.FC<{text: string; delay?: number; step?: number; style?: React.CSSProperties; hi?: string; hiColor?: string}> = ({text, delay = 0, step = 3, style, hi, hiColor}) => {
  const f = useCurrentFrame();
  return (
    <span style={style}>
      {text.split(' ').map((w, k) => {
        const s = interpolate(f - delay - k * step, [0, 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
        const lit = hi && w.includes(hi);
        return <span key={k} style={{display: 'inline-block', opacity: s, transform: `translateY(${(1 - s) * 18}px)`, filter: `blur(${(1 - s) * 6}px)`, marginRight: '0.28em', color: lit ? hiColor : undefined}}>{w}</span>;
      })}
    </span>
  );
};

const Rule: React.FC<{g: Grade; w?: number; delay?: number}> = ({g, w = 220, delay = 4}) => {
  const s = useSpring(delay, 30);
  return <div style={{height: 3, width: w * s, background: `linear-gradient(90deg, transparent, ${g.accent}, transparent)`, margin: '26px auto'}} />;
};

const Kicker: React.FC<{text?: string; g: Grade; delay?: number}> = ({text, g, delay = 0}) => {
  const s = useSpring(delay);
  if (!text) return null;
  return <div style={{...rise(s, 16), fontFamily: FONT_BODY, fontSize: 38, color: g.accent}}>{text}</div>;
};

const Center: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '0 170px', color: CREAM, ...style}}>{children}</AbsoluteFill>
);

const gold = (g: Grade): React.CSSProperties => ({background: `linear-gradient(180deg, ${g.light} 0%, ${g.accent} 70%, ${g.accent} 100%)`, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent', filter: `drop-shadow(0 6px 30px ${g.accent}55)`});

// ---------- card types ----------

export const Title: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const s = useSpring(6, 22);
  const track = 4;   // fixed: animating letter-spacing re-wrapped the title mid-animation
  return (
    <Center>
      <Kicker text={p.kicker} g={g} />
      <div style={{fontFamily: FONT_HEAD, fontWeight: 600, fontSize: p.title.length > 10 ? 150 : 190, lineHeight: 1.25, letterSpacing: track, ...gold(g), opacity: s, transform: `scale(${0.92 + 0.08 * s})`, marginTop: 20}}>
        {p.highlight ? p.title.split(' ').map((w: string, k: number) => <span key={k} style={w === p.highlight ? {color: g.light, WebkitTextFillColor: g.light, textShadow: `0 0 ${40 + 20 * Math.sin(f / 8)}px ${g.accent}`} : {}}>{w} </span>) : p.title}
      </div>
      {p.sub && <><Rule g={g} delay={14} /><div style={{...rise(useSpring(20)), fontFamily: FONT_BODY, fontSize: 56, color: CREAM}}>{p.sub}</div></>}
    </Center>
  );
};

export const Question: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  const glow = 30 + 15 * Math.sin(f / 10);
  const [q, mark] = [p.text.replace(/\?$/, ''), '?'];
  return (
    <Center>
      <div style={{fontFamily: FONT_HEAD, fontSize: 104, fontWeight: 600, lineHeight: 1.4, color: CREAM, textShadow: '0 4px 30px #0009'}}>
        <Words text={q} step={4} />
        <span style={{...gold(g), fontSize: 180, opacity: interpolate(f, [30, 45], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}), filter: `drop-shadow(0 0 ${glow}px ${g.accent})`}}>{mark}</span>
      </div>
    </Center>
  );
};

const ICONS: Record<string, string> = {
  'रिकॉर्ड': 'M30 10h40l14 14v66H30z M70 10v14h14 M40 44h34 M40 56h34 M40 68h24',
  'याद': 'M28 18h50a6 6 0 0 1 6 6v62H34a6 6 0 0 1-6-6z M28 80a6 6 0 0 1 6-6h50 M44 34h28 M44 46h20',
  'आस्था': 'M57 16c8 12 10 20 0 30c-10-10-8-18 0-30z M36 62h42 M40 62c0 10 7 18 17 18s17-8 17-18 M50 80l-6 10h26l-6-10',
};

export const Columns: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  return (
    <Center>
      <div style={{display: 'flex', gap: 56}}>
        {p.items.map((it: string, k: number) => {
          const fresh = p.fresh === k;
          const s = fresh ? useSpring(4) : 1;
          const lit = p.lit === k;
          const pulse = lit ? 0.5 + 0.5 * Math.sin(f / 9) : 0;
          return (
            <div key={k} style={{width: 420, height: 520, borderRadius: 22, border: `2px solid ${it ? g.accent : g.accent + '55'}`, background: lit ? `radial-gradient(circle at 50% 40%, ${g.accent}40, ${g.deep}cc)` : `${g.deep}99`,
              boxShadow: lit ? `0 0 ${60 + 40 * pulse}px ${g.accent}88` : '0 20px 60px #0008', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 34, backdropFilter: 'blur(6px)',
              opacity: p.lit !== undefined && !lit ? 0.55 : 1}}>
              {it && <svg width={150} height={150} viewBox="0 0 114 100" style={{...rise(s, 20)}}><path d={ICONS[it] || ''} fill="none" stroke={g.light} strokeWidth={3.5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={400} strokeDashoffset={400 * (1 - s)} /></svg>}
              <div style={{fontFamily: FONT_HEAD, fontSize: 84, fontWeight: 600, color: it ? CREAM : 'transparent', ...rise(s, 24)}}>{it || '·'}</div>
              {!it && <div style={{width: 90, height: 3, background: g.accent + '55'}} />}
            </div>
          );
        })}
      </div>
    </Center>
  );
};

export const Steps: React.FC<P> = ({p, g}) => {
  const words = p.words as string[] | undefined;
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 260px', color: CREAM}}>
      <div style={{position: 'relative'}}>
        <div style={{position: 'absolute', left: 38, top: 40, bottom: 40, width: 2, background: `linear-gradient(${g.accent}, ${g.accent}22)`}} />
        {p.items.slice(0, p.show).map((it: string, k: number) => {
          const s = useSpring(p.show === 5 && k < 3 ? 0 : (k - (p.show === 5 ? 3 : 0)) * 10 + 2);
          return (
            <div key={k} style={{display: 'flex', alignItems: 'center', gap: 44, margin: '22px 0', ...rise(s, 20), transform: `translateX(${(1 - s) * -40}px)`}}>
              <div style={{width: 78, height: 78, borderRadius: 78, border: `2px solid ${g.accent}`, background: g.deep, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT_HEAD, fontSize: 40, color: g.accent, flexShrink: 0}}>{k + 1}</div>
              <div style={{fontFamily: FONT_BODY, fontSize: 58}}>{it}</div>
            </div>
          );
        })}
      </div>
      {words && <div style={{display: 'flex', gap: 60, marginTop: 40, marginLeft: 122}}>
        {words.map((w, k) => { const s = useSpring(40 + k * 8); return <div key={k} style={{fontFamily: FONT_HEAD, fontSize: 76, fontWeight: 600, ...gold(g), ...rise(s)}}>{w}</div>; })}
      </div>}
    </AbsoluteFill>
  );
};

export const DateCard: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const s = useSpring(4, 26);
  const big = String(p.big); const long = big.length > 12;
  const ticks = Array.from({length: 41}, (_, k) => k);
  return (
    <Center>
      {p.pre && <div style={{...rise(useSpring(0)), fontFamily: FONT_HEAD, fontSize: 70, color: g.light, fontStyle: 'italic', textDecoration: `underline ${g.accent} 4px`, textUnderlineOffset: 14}}>{p.pre}</div>}
      <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: long ? 130 : 230, lineHeight: 1.15, ...gold(g), opacity: s, transform: `translateY(${(1 - s) * 30}px)`, letterSpacing: 2, whiteSpace: 'nowrap'}}>{big}</div>
      <div style={{display: 'flex', gap: 22, alignItems: 'flex-end', height: 40, margin: '24px 0', opacity: 0.8}}>
        {ticks.map((k) => <div key={k} style={{width: 2, height: k % 10 === 0 ? 36 : 16, background: k === 20 ? g.light : g.accent + '88', opacity: interpolate(f - Math.abs(k - 20) * 0.8, [0, 12], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}} />)}
      </div>
      {p.sub && <div style={{...rise(useSpring(14)), fontFamily: FONT_BODY, fontSize: 64, color: CREAM}}>{p.sub}</div>}
      {p.note && <div style={{...rise(useSpring(24)), marginTop: 26, fontFamily: FONT_BODY, fontSize: 36, color: g.light, border: `1.5px solid ${g.accent}88`, borderRadius: 40, padding: '8px 30px', background: '#0006'}}>{p.note}</div>}
    </Center>
  );
};

export const Label: React.FC<P> = ({p, g, seed}) => {
  const s = useSpring(2); const left = seed % 2 === 0;
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: left ? 'flex-start' : 'center', padding: left ? '0 0 0 220px' : 0, opacity: p.faded ? 0.45 : 1, filter: p.faded ? 'blur(2px)' : undefined}}>
      <div style={{textAlign: left ? 'left' : 'center', color: CREAM}}>
        <Kicker text={p.kicker} g={g} />
        <div style={{display: 'flex', alignItems: 'center', gap: 34, justifyContent: left ? 'flex-start' : 'center'}}>
          {left && <div style={{width: 8, height: 130 * s, background: g.accent, borderRadius: 4}} />}
          <div style={{fontFamily: FONT_HEAD, fontWeight: 600, fontSize: p.text.length > 24 ? 84 : 112, lineHeight: 1.3, maxWidth: 1450, textShadow: '0 6px 40px #000a'}}><Words text={p.text} step={3} delay={4} /></div>
        </div>
        {p.sub && <div style={{...rise(useSpring(16)), fontFamily: FONT_BODY, fontSize: 52, color: g.light, marginTop: 18, marginLeft: left ? 42 : 0}}>{p.sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

// a library index card for a source
export const Source: React.FC<P> = ({p, g, seed}) => {
  const s = useSpring(0, 16); const tilt = (seed % 5 - 2) * 0.8;
  return (
    <Center>
      <div style={{position: 'relative', width: 1180, padding: '70px 90px 80px', borderRadius: 6, color: INK, textAlign: 'left',
        isolation: 'isolate', boxShadow: '0 40px 90px #000c, 0 4px 0 #0003',
        transform: `translateY(${(1 - s) * 120}px) rotate(${tilt * s}deg)`, opacity: s}}>
        <PaperTex />
        <div style={{position: 'absolute', left: 0, right: 0, top: 150, height: 2, background: '#b8463a66'}} />
        {[0, 1, 2].map((k) => <div key={k} style={{position: 'absolute', left: 0, right: 0, top: 230 + k * 64, height: 1, background: '#4a6a9a33'}} />)}
        <div style={{fontFamily: FONT_BODY, fontSize: 34, color: '#8a3a2a'}}>{p.head ?? 'स्रोत'}</div>
        <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: p.title.length > 18 ? 80 : 96, lineHeight: 1.25, marginTop: 34}}><Words text={p.title} delay={8} /></div>
        <div style={{fontFamily: FONT_BODY, fontSize: 46, marginTop: 18, color: '#4a3a28', ...rise(useSpring(18))}}>{p.meta}</div>
        <div style={{position: 'absolute', right: 70, top: -26, width: 34, height: 110, border: '5px solid #9aa0a8', borderRadius: 18, transform: 'rotate(8deg)'}} />
      </div>
    </Center>
  );
};

// a quotation on a sheet of paper; the label says it is a translation when it is one
export const Quote: React.FC<P> = ({p, g, seed}) => {
  const s = useSpring(0, 16); const tilt = (seed % 3 - 1) * 0.7;
  const text: string = p.text; const size = text.length > 120 ? 54 : text.length > 70 ? 64 : 78;
  return (
    <Center>
      <div style={{position: 'relative', width: 1400, padding: '90px 120px 80px', color: INK, textAlign: 'left', isolation: 'isolate',
        boxShadow: `0 50px 100px #000d, 0 0 120px ${g.accent}22`, transform: `translateY(${(1 - s) * 80}px) rotate(${tilt}deg)`, opacity: s}}>
        <PaperTex />
        <div style={{position: 'absolute', left: 50, top: 6, fontFamily: FONT_HEAD, fontSize: 220, color: g.accent, opacity: 0.55, lineHeight: 1}}>“</div>
        {p.label && <div style={{position: 'absolute', right: 60, top: 40, fontFamily: FONT_BODY, fontSize: 32, color: '#7a2a1a', border: '2px solid #7a2a1a99', padding: '4px 20px', borderRadius: 6, transform: 'rotate(2deg)'}}>{p.label}</div>}
        <div style={{fontFamily: FONT_HEAD, fontSize: size, lineHeight: 1.55, marginTop: 30}}><Words text={text} step={2} delay={10} /></div>
        {p.source && <div style={{marginTop: 40, fontFamily: FONT_BODY, fontSize: 38, color: '#5a4630', borderTop: '1.5px solid #5a463055', paddingTop: 20, ...rise(useSpring(24))}}>{p.source}</div>}
      </div>
    </Center>
  );
};

export const WordsCard: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  return (
    <Center>
      <div style={{display: 'flex', flexDirection: p.vertical ? 'column' : 'row', gap: p.vertical ? 30 : 80, alignItems: 'center'}}>
        {p.items.map((w: string, k: number) => {
          const s = useSpring(k * 12);
          const bl = p.blur ? interpolate(f, [k * 12 + 25, k * 12 + 55], [0, 9], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
          return <div key={k} style={{fontFamily: FONT_HEAD, fontWeight: 600, fontSize: p.vertical ? 104 : 120, ...(k === p.items.length - 1 && !p.blur ? gold(g) : {color: CREAM}), ...rise(s), filter: `blur(${bl}px)`, textShadow: '0 6px 40px #000a'}}>{w}</div>;
        })}
      </div>
    </Center>
  );
};

export const Morph: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const m = interpolate(f, [durationInFrames * 0.3, durationInFrames * 0.55], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const st: React.CSSProperties = {position: 'absolute', fontFamily: FONT_HEAD, fontWeight: 600, fontSize: 170};
  return (
    <Center>
      <div style={{position: 'relative', width: 1400, height: 260, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{...st, color: CREAM, opacity: 1 - m, filter: `blur(${m * 14}px)`}}>{p.from}</div>
        <div style={{...st, ...gold(g), opacity: m, filter: `blur(${(1 - m) * 14}px)`}}>{p.to}</div>
      </div>
    </Center>
  );
};

export const Stamp: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - 8, fps, config: {damping: 9, mass: 0.6}});
  return (
    <Center>
      <Kicker text={p.kicker} g={g} />
      <div style={{marginTop: 30, fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 120, color: '#e2604a', border: '10px double #e2604a', padding: '20px 70px', borderRadius: 18,
        transform: `rotate(-5deg) scale(${2.2 - 1.2 * s})`, opacity: Math.min(1, s * 1.4), textShadow: '0 0 1px #e2604a', mixBlendMode: 'screen', }}>{p.text}</div>
    </Center>
  );
};

export const Blanks: React.FC<P> = ({p, g}) => (
  <Center>
    <div style={{display: 'flex', gap: 70}}>
      {p.items.map((t: string, k: number) => {
        const s = useSpring(k * 10); const x = useSpring(30 + k * 10, 12);
        return (
          <div key={k} style={{position: 'relative', width: 640, padding: '70px 50px', isolation: 'isolate', color: INK, boxShadow: '0 30px 70px #000c', ...rise(s, 60), transform: `rotate(${k ? 2 : -2}deg) translateY(${(1 - s) * 60}px)`}}>
            <PaperTex />
            <div style={{fontFamily: FONT_HEAD, fontSize: 66, opacity: 0.35}}>“{t}”</div>
            <div style={{position: 'absolute', left: 40, right: 40, top: '50%', height: 5, background: '#b8463a', transform: `scaleX(${x})`, transformOrigin: 'left'}} />
            <div style={{fontFamily: FONT_BODY, fontSize: 40, color: '#b8463a', marginTop: 24, opacity: x}}>{p.note}</div>
          </div>
        );
      })}
    </div>
  </Center>
);

export const Flow: React.FC<P> = ({p, g}) => (
  <Center>
    <div style={{display: 'flex', flexDirection: p.vertical ? 'column' : 'row', alignItems: 'center', gap: 30}}>
      {p.items.map((t: string, k: number) => {
        const s = useSpring(k * 22); const a = useSpring(k * 22 + 12, 30);
        return (
          <React.Fragment key={k}>
            {k > 0 && <svg width={p.vertical ? 60 : 160} height={p.vertical ? 110 : 60} style={{opacity: a}}>
              {p.vertical ? <path d="M30 0 V90 M14 74 L30 92 L46 74" stroke={g.accent} strokeWidth={4} fill="none" strokeDasharray={140} strokeDashoffset={140 * (1 - a)} />
                : <path d="M0 30 H140 M124 14 L142 30 L124 46" stroke={g.accent} strokeWidth={4} fill="none" strokeDasharray={200} strokeDashoffset={200 * (1 - a)} />}
            </svg>}
            <div style={{fontFamily: FONT_HEAD, fontWeight: 600, fontSize: 76, color: CREAM, padding: '40px 64px', borderRadius: 20, border: `2px solid ${g.accent}`, background: `${g.deep}cc`, boxShadow: `0 20px 60px #000a, inset 0 0 40px ${g.accent}22`, ...rise(s)}}>{t}</div>
          </React.Fragment>
        );
      })}
    </div>
  </Center>
);

export const Layers: React.FC<P> = ({p, g}) => (
  <Center>
    <div style={{position: 'relative', width: 1300, height: 640}}>
      {p.items.slice(0, p.show).map((t: string, k: number) => {
        const s = useSpring(p.show === 3 && k < 2 ? 0 : k * 16);
        return (
          <div key={k} style={{position: 'absolute', left: k * 70, top: 40 + k * 170, width: 1100, padding: '40px 50px', borderRadius: 16, background: `linear-gradient(90deg, ${g.mid}ee, ${g.deep}ee)`, border: `1.5px solid ${g.accent}88`,
            boxShadow: '0 24px 60px #000b', display: 'flex', gap: 30, alignItems: 'center', opacity: s * (1 - k * 0.12), transform: `translateY(${(1 - s) * 40}px)`, filter: `blur(${k * 0.6}px)`}}>
            <div style={{fontFamily: FONT_HEAD, fontSize: 64, color: g.accent}}>{k + 1}</div>
            <div style={{fontFamily: FONT_BODY, fontSize: 52, color: CREAM, textAlign: 'left'}}>{t}</div>
          </div>
        );
      })}
    </div>
  </Center>
);

export const Books: React.FC<P> = ({p, g}) => (
  <Center>
    <div style={{display: 'flex', gap: 50, alignItems: 'flex-end'}}>
      {p.items.map((t: string, k: number) => {
        const s = useSpring(k * 10);
        return <div key={k} style={{width: 330, height: 440, borderRadius: '6px 14px 14px 6px', background: `linear-gradient(90deg, #0004 0 22px, transparent 22px), linear-gradient(160deg, ${[g.mid, '#5a3a22', '#3a2a40'][k]}, ${g.deep})`,
          border: `1.5px solid ${g.accent}66`, boxShadow: '0 30px 70px #000c', display: 'flex', alignItems: 'center', justifyContent: 'center', padding: 30, fontFamily: FONT_HEAD, fontSize: 50, color: g.light, ...rise(s, 80)}}>{t}</div>;
      })}
    </div>
    <svg width={900} height={110} style={{opacity: useSpring(34)}}><path d="M150 0 Q450 110 450 100 M750 0 Q450 110 450 100 M450 0 V100" stroke={g.accent} strokeWidth={3} fill="none" /></svg>
    <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 96, ...gold(g), ...rise(useSpring(44))}}>{p.target}</div>
  </Center>
);

export const Define: React.FC<P> = ({p, g}) => {
  const s = useSpring(0); const m = useSpring(18);
  return (
    <Center>
      <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 220, ...gold(g), ...rise(s)}}>{p.word}</div>
      <div style={{width: 600 * m, height: 2, background: g.accent, margin: '10px 0 30px'}} />
      <div style={{fontFamily: FONT_BODY, fontSize: 40, color: g.light, opacity: m}}>{p.head ?? 'अर्थ'}</div>
      <div style={{fontFamily: FONT_HEAD, fontSize: 96, color: CREAM, ...rise(m)}}>{p.meaning}</div>
    </Center>
  );
};

export const ListCard: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 240px', color: CREAM}}>
      {p.items.map((t: string, k: number) => {
        const isNew = p.lit === k || p.lit === undefined;
        // a continued list (p.cont) is already on screen: nothing re-enters, only the highlight dissolves across
        const s = p.cont ? 1 : useSpring(p.lit === k ? 6 : p.lit !== undefined ? 0 : k * 14);
        const lit = p.lit === k || p.lit === -1;
        return (
          <div key={k} style={{display: 'flex', gap: 34, alignItems: 'center', margin: '20px 0', ...rise(s, 24), opacity: s * (p.lit !== undefined && !lit ? 0.5 : 1)}}>
            <div style={{width: 22, height: 22, transform: 'rotate(45deg)', background: p.open ? 'transparent' : g.accent, border: `3px solid ${g.accent}`, flexShrink: 0, boxShadow: lit ? `0 0 30px ${g.accent}` : undefined}} />
            <div style={{fontFamily: FONT_HEAD, fontSize: 64, fontWeight: 500, color: lit ? g.light : CREAM}}>{t}</div>
          </div>
        );
      })}
      {p.note && <div style={{marginTop: 40, fontFamily: FONT_BODY, fontSize: 34, color: g.light, opacity: 0.8 * useSpring(20)}}>{p.note}</div>}
    </AbsoluteFill>
  );
};

export const Figure: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  const v = interpolate(f, [6, 60], [0, p.num], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  // the count keeps the final number's width (a fixed box), and every digit sits in its own fixed cell: the head font
  // ignores tabular-nums, so without the cells the number slid sideways as it counted (shaadi v2, 3 glitches)
  const fmt = (x: number) => Number.isInteger(p.num) ? Math.round(x).toLocaleString('en-IN') : x.toFixed(2);
  const cells = (s: string) => [...s].map((ch, i) => /\d/.test(ch)
    ? <span key={i} style={{display: 'inline-block', width: '0.6em', textAlign: 'center'}}>{ch}</span> : <span key={i}>{ch}</span>);
  return (
    <Center>
      <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 250, ...gold(g)}}><span style={{display: 'inline-block', minWidth: `${fmt(p.num).length * 0.62}em`, textAlign: 'right', fontVariantNumeric: 'tabular-nums'}}>{cells(fmt(v))}</span> <span style={{fontSize: 140}}>{p.unit}</span></div>
      <Rule g={g} w={500} delay={30} />
      <div style={{fontFamily: FONT_BODY, fontSize: 56, ...rise(useSpring(30))}}>{p.sub}</div>
    </Center>
  );
};

export const Split: React.FC<P> = ({p, g}) => {
  const a = useSpring(0); const b = useSpring(30);
  // one size for both heads, small enough that the longer one fits its half on one line ("Generator se rishta")
  const size = Math.min(110, Math.floor(1440 / Math.max(p.left[0].length, p.right[0].length)));
  const half = (side: string[], s: number, x: number, accent: string) => (
    <div style={{flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', padding: '0 40px', opacity: s, transform: `translateX(${(1 - s) * x}px)`}}>
      <div style={{fontFamily: FONT_HEAD, fontSize: size, fontWeight: 700, color: accent, textAlign: 'center', lineHeight: 1.15}}>{side[0]}</div>
      <div style={{fontFamily: FONT_BODY, fontSize: 54, color: CREAM, marginTop: 20, textAlign: 'center', maxWidth: 640}}>{side[1]}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{flexDirection: 'row', padding: '0 120px'}}>
      {half(p.left, a, -60, g.light)}
      <div style={{width: 2, margin: '220px 0', background: `linear-gradient(transparent, ${g.accent}, transparent)`}} />
      {half(p.right, b, 60, g.accent)}
    </AbsoluteFill>
  );
};

export const Statement: React.FC<P> = ({p}) => (
  <Center><div style={{fontFamily: FONT_HEAD, fontSize: 68, lineHeight: 1.5, textShadow: '0 6px 40px #000a'}}><Words text={p.text} step={2} /></div></Center>
);

// --- rewind moments: one fact shown moving, so it is worth seeing twice ---

// a part of a whole: the whole fills, then the part fills to its share ("karib ek-tihaai")
export const Fraction: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [8, 34], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const b = interpolate(f, [44, 84], [0, p.frac], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const sa = useSpring(0); const sb = useSpring(30); const sc = useSpring(80);
  const disc = (share: number, label: string, s: number, color: string) => (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, ...rise(s)}}>
      <div style={{width: 400, height: 400, borderRadius: '50%', border: `3px solid ${g.accent}aa`, boxShadow: `0 0 80px ${color}44, inset 0 0 60px #0008`,
        background: `conic-gradient(${color} 0 ${share * 360}deg, #ffffff0d ${share * 360}deg 360deg)`}} />
      <div style={{fontFamily: FONT_BODY, fontSize: 46, color: CREAM}}>{label}</div>
    </div>
  );
  return (
    <Center>
      <Kicker text={p.kicker} g={g} />
      <div style={{display: 'flex', gap: 200, marginTop: 40}}>
        {disc(a, p.whole, sa, '#d9a05b')}
        {disc(b, p.part, sb, g.accent)}
      </div>
      <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 84, marginTop: 40, ...gold(g), ...rise(sc)}}>{p.sub}</div>
    </Center>
  );
};

// two journeys on one clock: both start together, the short one stops, the long one keeps going
export const Race: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const max = Math.max(...p.hours);
  const run = interpolate(f, [12, Math.max(40, durationInFrames * 0.75)], [0, max], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const s0 = useSpring(0); const s1 = useSpring(8);
  return (
    <AbsoluteFill style={{justifyContent: 'center', padding: '0 200px', gap: 90, color: CREAM}}>
      {p.labels.map((label: string, k: number) => {
        const h = Math.min(run, p.hours[k]); const done = run >= p.hours[k]; const c = k ? g.accent : g.light;
        return (
          <div key={k} style={rise(k ? s1 : s0)}>
            <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: FONT_HEAD, fontSize: 64, marginBottom: 22}}>
              <span style={{color: c}}>{label}</span>
              <span style={{fontVariantNumeric: 'tabular-nums', color: done ? c : CREAM}}>{Math.floor(h)} {p.unit}</span>
            </div>
            <div style={{height: 34, borderRadius: 17, background: '#ffffff12', overflow: 'hidden'}}>
              <div style={{height: '100%', width: `${(h / max) * 100}%`, borderRadius: 17, background: k ? `linear-gradient(90deg, ${g.mid}, ${g.accent})` : g.light,
                boxShadow: done ? `0 0 30px ${c}` : undefined}} />
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// the same place, then and now: a line sweeps across and the later picture replaces the earlier one
export const Wipe: React.FC<P> = ({p, g, slug}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const w = interpolate(f, [durationInFrames * 0.22, durationInFrames * 0.6], [0, 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const sc = interpolate(f, [0, durationInFrames], [1.04, 1.12]);
  const img = (name: string) => <Img src={staticFile(`${slug}/frames/${name}.jpg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc})`}} />;
  const tag = (text: string, side: 'left' | 'right', o: number) => (
    <div style={{position: 'absolute', top: 70, [side]: 80, opacity: o, fontFamily: FONT_HEAD, fontSize: 56, color: CREAM, textShadow: '0 4px 24px #000', padding: '8px 26px',
      border: `2px solid ${g.accent}`, borderRadius: 8, background: '#000a'}}>{text}</div>
  );
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {img(p.before)}
      <AbsoluteFill style={{clipPath: `inset(0 ${100 - w}% 0 0)`}}>{img(p.after)}</AbsoluteFill>
      {w > 0 && w < 100 && <div style={{position: 'absolute', top: 0, bottom: 0, left: `${w}%`, width: 6, background: CREAM, boxShadow: `0 0 40px 10px ${g.accent}`}} />}
      {tag(p.labels[0], 'left', interpolate(w, [0, 30], [1, 0], {extrapolateRight: 'clamp'}))}
      {tag(p.labels[1], 'right', interpolate(w, [60, 100], [0, 1], {extrapolateLeft: 'clamp'}))}
    </AbsoluteFill>
  );
};

// heat spreading out from the machine: a ring of melted snow grows to its measured size
export const Melt: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const s = useSpring(40);
  const r = interpolate(f, [10, 80], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const R = 110 + r * 230; const glow = 0.6 + 0.4 * Math.sin(f / 6);
  return (
    <Center>
      <div style={{position: 'relative', width: 1000, height: 760, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
        <div style={{position: 'absolute', left: 500 - R, top: 380 - R, width: R * 2, height: R * 2, borderRadius: '50%', border: `3px dashed ${CREAM}88`,
          background: `radial-gradient(circle, ${g.accent}55 0%, #7fb4d633 55%, transparent 72%)`}} />
        <div style={{position: 'absolute', left: 425, top: 305, width: 150, height: 150, borderRadius: '50%', background: 'radial-gradient(circle at 40% 35%, #bdbdbd, #555 70%)',
          boxShadow: `0 0 ${50 + 40 * glow}px ${g.accent}`, border: '10px dotted #777', boxSizing: 'border-box'}} />
        <div style={{position: 'absolute', left: 575, top: 379, width: Math.max(0, R - 75), height: 3, background: CREAM}} />
        <div style={{position: 'absolute', left: 575 + Math.max(0, R - 75) / 2 - 160, top: 250, width: 320, textAlign: 'center', fontFamily: FONT_HEAD, fontWeight: 700,
          fontSize: 92, fontVariantNumeric: 'tabular-nums', ...gold(g)}}>{Math.round(r * p.num)} {p.unit}</div>
      </div>
      <div style={{fontFamily: FONT_BODY, fontSize: 52, color: CREAM, marginTop: 10, ...rise(s)}}>{p.sub}</div>
    </Center>
  );
};

// time running forward while the plutonium halves: the year counts up, the bar shrinks to half
export const HalfLife: React.FC<P> = ({p, g}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig(); const s = useSpring(30);
  const t = interpolate(f, [16, Math.max(60, durationInFrames * 0.7)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  const year = Math.round(p.from + t * (p.half - p.from)); const left = 100 * Math.pow(0.5, t);
  return (
    <Center>
      <div style={{fontFamily: FONT_HEAD, fontWeight: 700, fontSize: 200, lineHeight: 1, fontVariantNumeric: 'tabular-nums', ...gold(g)}}>{year}</div>
      <div style={{width: 1300, marginTop: 70}}>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: FONT_BODY, fontSize: 40, color: CREAM, marginBottom: 14}}>
          <span>{p.from}</span><span style={{color: g.accent}}>{p.years} saal</span><span>{p.half}</span>
        </div>
        <div style={{height: 10, background: '#ffffff22', borderRadius: 5}}><div style={{height: '100%', width: `${t * 100}%`, background: g.accent, borderRadius: 5}} /></div>
        <div style={{marginTop: 60, height: 70, borderRadius: 12, background: '#ffffff10', overflow: 'hidden', border: `1.5px solid ${g.accent}66`}}>
          <div style={{height: '100%', width: `${left}%`, background: 'linear-gradient(90deg, #6b8f3a, #b4d65a)', boxShadow: '0 0 40px #b4d65a66'}} />
        </div>
        <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: FONT_BODY, fontSize: 40, color: CREAM, marginTop: 14}}>
          <span>Plutonium</span><span style={{fontVariantNumeric: 'tabular-nums'}}>{Math.round(left)}%</span>
        </div>
      </div>
      <div style={{fontFamily: FONT_BODY, fontSize: 48, color: g.light, marginTop: 40, ...rise(s)}}>{p.sub}</div>
    </Center>
  );
};

export const CARD_TYPES: Record<string, React.FC<P>> = {
  title: Title, question: Question, columns: Columns, steps: Steps, date: DateCard, label: Label, source: Source, quote: Quote,
  words: WordsCard, morph: Morph, stamp: Stamp, blanks: Blanks, flow: Flow, layers: Layers, books: Books, define: Define,
  list: ListCard, figure: Figure, split: Split, statement: Statement,
  fraction: Fraction, race: Race, wipe: Wipe, melt: Melt, halflife: HalfLife,
};
