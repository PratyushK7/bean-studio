import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// The Cinema look (the owner's pick from the style lab, 21 Dec 2026; the old cards were "boring, not clean, nothing
// special"). The scene's own picture stays sharp behind the card and only darkens where the words sit; the words are big
// condensed Khand (the thumbnails' font) in white with one marigold accent, and Mukta for small text. One way of moving:
// expo ease-out, lines rising out of a mask, words arriving as they are read, rules that draw. No blur, rays, glow or dust.
// Used for pahad-ki-shaadi and every later video (Root.tsx); the earlier videos keep the classic cards (Cards.tsx).

export const MARI = '#FFB627';
const WHITE = '#ffffff';
type P = {p: any; slug: string; bg: string};

// ---------- motion ----------
const E = Easing.bezier(0.16, 1, 0.3, 1);
const pr = (f: number, a: number, len = 22) => interpolate(f, [a, a + len], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: E});
const useP = (a: number, len = 22) => pr(useCurrentFrame(), a, len);

// a line rises out of a mask (the padding leaves room for Devanagari marks above and below)
const Rise: React.FC<{d: number; children: React.ReactNode; style?: React.CSSProperties; skip?: boolean}> = ({d, children, style, skip}) => {
  const s = useP(d, 26);
  return <div style={{overflow: 'hidden', padding: '0.2em 0', margin: '-0.2em 0', ...style}}><div style={{transform: `translateY(${skip ? 0 : (1 - s) * 115}%)`}}>{children}</div></div>;
};
// words arrive one after another, as if read
const Read: React.FC<{text: string; d: number; step?: number; gap?: number; color?: (w: string, k: number) => string | undefined}> = ({text, d, step = 2, gap = 0.24, color}) => {
  const f = useCurrentFrame();
  return <>{text.split(' ').map((w, k) => {
    const s = pr(f, d + k * step, 12);
    return <span key={k} style={{display: 'inline-block', opacity: s, transform: `translateY(${(1 - s) * 0.18}em)`, marginRight: `${gap}em`, color: color?.(w, k)}}>{w}</span>;
  })}</>;
};
// a count like an odometer: the final number's cells are laid out from the first frame and the current value fills them
// from the right, so nothing moves when it gains a digit or a comma (left-aligned, 9 -> 10 and 999 -> 1,000 shifted the
// whole number: 6 glitches in shaadi v4)
const fmtN = (num: number, v: number) => (Number.isInteger(num) ? Math.round(v).toLocaleString('en-IN') : v.toFixed(2));
const Count: React.FC<{num: number; d: number; cell?: number; len?: number}> = ({num, d, cell = 0.44, len = 42}) => {
  const f = useCurrentFrame();
  const v = interpolate(f, [d, d + len], [0, num], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const fin = fmtN(num, num); const cur = fmtN(num, v).padStart(fin.length, ' ');
  return <>{[...fin].map((fc, i) => (
    <span key={i} style={{display: 'inline-block', width: /\d/.test(fc) ? `${cell}em` : '0.2em', textAlign: 'center'}}>{cur[i] === ' ' ? ' ' : cur[i]}</span>
  ))}</>;
};
const Bar: React.FC<{d: number; w: number; h?: number; color?: string; vertical?: boolean; style?: React.CSSProperties}> = ({d, w, h = 6, color = MARI, vertical, style}) => {
  const s = useP(d, 28);
  return <div style={{width: vertical ? h : w, height: vertical ? w : h, background: color, transform: vertical ? `scaleY(${s})` : `scaleX(${s})`, transformOrigin: vertical ? 'top' : 'left', flexShrink: 0, ...style}} />;
};

// ---------- type ----------
const K = (size: number, color = WHITE): React.CSSProperties => ({fontFamily: 'Khand', fontWeight: 700, fontSize: size, lineHeight: 0.98, color});
const M = (size: number, o = 0.88): React.CSSProperties => ({fontFamily: 'Mukta', fontSize: size, lineHeight: 1.3, color: `rgba(255,255,255,${o})`});
const Tag: React.FC<{children: React.ReactNode; color?: string; style?: React.CSSProperties}> = ({children, color = MARI, style}) => (
  <div style={{fontFamily: 'Mukta', fontSize: 32, letterSpacing: '0.22em', textTransform: 'uppercase', color, ...style}}>{children}</div>
);
// the largest Khand size up to max at which the longest line still fits the width (Khand averages about 0.42em a letter)
const fitK = (lines: string[], max: number, width = 1560) => Math.min(max, Math.floor(width / (Math.max(...lines.map((l) => l.length)) * 0.42)));
const Left: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <AbsoluteFill style={{padding: '0 150px', justifyContent: 'center', color: WHITE, ...style}}>{children}</AbsoluteFill>
);
// split a line in two for a white + marigold pair: at a comma or colon, else before the last word
const twoParts = (t: string): [string, string] => {
  const m = t.match(/^(.+?[,:])\s+(.+)$/);
  if (m) return [m[1], m[2]];
  const w = t.split(' ');
  return w.length > 1 ? [w.slice(0, -1).join(' '), w[w.length - 1]] : ['', t];
};

// ---------- the picture behind a card ----------
// how much darker the whole picture goes, beyond the side gradient, for cards that spread across the frame
const DIM: Record<string, number> = {split: 0.5, list: 0.45, flow: 0.5, steps: 0.45, quote: 0.2, statement: 0.3, question: 0.2, race: 0.5, fraction: 0.5, blanks: 0.5, words: 0.1, morph: 0.2, title: 0.25};
export const CinemaBackdrop: React.FC<{slug: string; bg: string; type: string}> = ({slug, bg, type}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const t = f / Math.max(durationInFrames, 1); const dim = DIM[type] ?? 0;
  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <Img src={staticFile(`${slug}/frames/${bg}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.03 + 0.05 * t})`}} />
      <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,.9) 0%, rgba(0,0,0,.78) 36%, rgba(0,0,0,.25) 72%, rgba(0,0,0,.1) 100%)'}} />
      <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(0,0,0,.6) 0%, transparent 35%)'}} />
      {dim > 0 && <AbsoluteFill style={{background: `rgba(0,0,0,${dim})`}} />}
    </AbsoluteFill>
  );
};

// ---------- cards ----------
const Title: React.FC<P> = ({p}) => {
  const size = fitK([p.title], 230);
  return (
    <Left>
      {p.kicker && <Rise d={0}><Tag style={{marginBottom: 24}}>{p.kicker}</Tag></Rise>}
      <Rise d={4}><div style={K(size)}>{p.highlight ? p.title.split(' ').map((w: string, k: number) => <span key={k} style={{color: w === p.highlight ? MARI : WHITE}}>{w} </span>) : p.title}</div></Rise>
      {p.sub && <><Bar d={16} w={160} style={{margin: '34px 0 26px'}} /><Rise d={20}><div style={M(50)}>{p.sub}</div></Rise></>}
    </Left>
  );
};

const Question: React.FC<P> = ({p}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  return (
    <Left>
      {/* a long question takes two lines at a big size rather than one small line */}
      <div style={{...K(p.text.length > 24 ? fitK([p.text.slice(0, Math.ceil(p.text.length / 2) + 4)], 190, 1560) : fitK([p.text], 230, 1600)), lineHeight: 1.05, maxWidth: 1620,
        transform: `scale(${1 + 0.03 * f / durationInFrames})`, transformOrigin: 'left center'}}>
        <Read text={p.text} d={2} step={5} gap={0.18} color={(w) => (w.includes('?') ? MARI : undefined)} />
      </div>
    </Left>
  );
};

const DateCard: React.FC<P> = ({p}) => {
  const big = String(p.big);
  return (
    <Left>
      {p.pre && <Rise d={0}><div style={{...M(52), marginBottom: 10}}>{p.pre}</div></Rise>}
      <Rise d={2}><div style={{...K(fitK([big], 420)), lineHeight: 0.85, whiteSpace: 'nowrap'}}>{big}</div></Rise>
      <Bar d={16} w={520} h={8} style={{margin: '36px 0 30px'}} />
      {p.sub && <Rise d={20}><div style={M(52, 0.92)}>{p.sub}</div></Rise>}
      {p.note && <Rise d={28} style={{marginTop: 26}}><Tag style={{display: 'inline-block', border: `2px solid ${MARI}`, padding: '6px 20px 2px'}}>{p.note}</Tag></Rise>}
    </Left>
  );
};

const Label: React.FC<P> = ({p}) => {
  const size = p.text.length > 28 ? 100 : p.text.length > 16 ? 130 : 160;
  return (
    <Left style={{opacity: p.faded ? 0.45 : 1}}>
      {p.kicker && <Rise d={0}><Tag style={{marginBottom: 26}}>{p.kicker}</Tag></Rise>}
      <div style={{display: 'flex', gap: 44, alignItems: 'stretch'}}>
        <Bar d={2} w={size * 1.1} h={8} vertical />
        <div style={{...K(size), maxWidth: 1450}}><Read text={p.text} d={4} step={3} gap={0.2} /></div>
      </div>
      {p.sub && <Rise d={18} style={{marginTop: 26, marginLeft: 52}}><div style={M(48)}>{p.sub}</div></Rise>}
    </Left>
  );
};

const Source: React.FC<P> = ({p}) => (
  <Left>
    <Rise d={0}><Tag style={{marginBottom: 26}}>{p.head ?? 'स्रोत'}</Tag></Rise>
    <Rise d={4}><div style={K(fitK([p.title], 140))}>{p.title}</div></Rise>
    <Bar d={16} w={160} style={{margin: '32px 0 24px'}} />
    {p.meta && <Rise d={20}><div style={M(46)}>{p.meta}</div></Rise>}
  </Left>
);

const Quote: React.FC<P> = ({p}) => {
  const n = p.text.length; const size = n > 140 ? 54 : n > 90 ? 62 : 70;
  return (
    <Left>
      <div style={{display: 'flex', gap: 50}}>
        <Bar d={0} w={460} h={8} vertical />
        <div>
          {p.label && <Rise d={2}><Tag style={{marginBottom: 30}}>{p.label}</Tag></Rise>}
          <div style={{...M(size, 1), maxWidth: 1340}}><Read text={p.text} d={6} /></div>
          {p.source && <Rise d={30} style={{marginTop: 40}}><Tag color="rgba(255,255,255,.7)" style={{fontSize: 28}}>{p.source}</Tag></Rise>}
        </div>
      </div>
    </Left>
  );
};

// one line after another, stacked; the last in marigold (or, with blur, the earlier ones fade back)
const WordsCard: React.FC<P> = ({p}) => {
  const f = useCurrentFrame(); const items: string[] = p.items;
  const size = fitK(items, 200);
  return (
    <Left>
      {items.map((w, k) => {
        const back = p.blur ? interpolate(f, [k * 12 + 25, k * 12 + 55], [1, 0.35], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
        return <Rise key={k} d={k * 12}><div style={{...K(size, k === items.length - 1 && !p.blur ? MARI : WHITE), opacity: back}}>{w}</div></Rise>;
      })}
    </Left>
  );
};

// the first word is struck through, then the word that replaces it rises below
const Morph: React.FC<P> = ({p}) => {
  const {durationInFrames} = useVideoConfig(); const a = Math.round(durationInFrames * 0.3);
  const strike = useP(a, 18); const size = fitK([p.from, p.to], 200);
  return (
    <Left>
      <div style={{position: 'relative', display: 'inline-block', alignSelf: 'flex-start'}}>
        <Rise d={0}><div style={{...K(size), opacity: 1 - 0.55 * strike}}>{p.from}</div></Rise>
        <div style={{position: 'absolute', left: -10, right: -10, top: '50%', height: 10, background: MARI, transform: `scaleX(${strike})`, transformOrigin: 'left'}} />
      </div>
      <Rise d={a + 12}><div style={K(size, MARI)}>{p.to}</div></Rise>
    </Left>
  );
};

const Stamp: React.FC<P> = ({p}) => {
  const [a, b] = twoParts(p.text); const size = fitK([a, b], 200);
  return (
    <Left>
      {p.kicker && <Rise d={0}><Tag style={{marginBottom: 26}}>{p.kicker}</Tag></Rise>}
      {a && <Rise d={4}><div style={K(size)}>{a}</div></Rise>}
      <Rise d={a ? 12 : 4}><div style={K(size, MARI)}>{b}</div></Rise>
    </Left>
  );
};

// words that were never written: each struck through, with the note below
const Blanks: React.FC<P> = ({p}) => {
  const f = useCurrentFrame();
  return (
    <Left>
      <div style={{display: 'flex', gap: 90, flexWrap: 'wrap'}}>
        {p.items.map((t: string, k: number) => {
          const x = pr(f, 30 + k * 10, 18);
          return (
            <div key={k} style={{position: 'relative'}}>
              <Rise d={k * 10}><div style={{...K(110), opacity: 1 - 0.5 * x}}>“{t}”</div></Rise>
              <div style={{position: 'absolute', left: -8, right: -8, top: '50%', height: 8, background: MARI, transform: `scaleX(${x})`, transformOrigin: 'left'}} />
            </div>
          );
        })}
      </div>
      {p.note && <Rise d={46} style={{marginTop: 40}}><div style={M(48)}>{p.note}</div></Rise>}
    </Left>
  );
};

// one thing leading to the next: arrows that draw between the steps
const Flow: React.FC<P> = ({p}) => {
  const f = useCurrentFrame(); const items: string[] = p.items; const v = p.vertical;
  const size = v ? fitK(items, 130) : Math.min(120, Math.floor((1560 - (items.length - 1) * 190) / (items.join('').length * 0.42)));
  return (
    <Left>
      <div style={{display: 'flex', flexDirection: v ? 'column' : 'row', alignItems: v ? 'flex-start' : 'center', gap: v ? 10 : 34}}>
        {items.map((t, k) => {
          const a = pr(f, k * 20 + 10, 20);
          return (
            <React.Fragment key={k}>
              {k > 0 && <svg width={v ? 80 : 140} height={v ? 90 : 60} style={{overflow: 'visible', marginLeft: v ? 20 : 0}}>
                {v ? <path d="M30 0 V70 M12 54 L30 74 L48 54" stroke={MARI} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - a} />
                  : <path d="M0 30 H124 M104 10 L126 30 L104 50" stroke={MARI} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - a} />}
              </svg>}
              <Rise d={k * 20}><div style={K(size, k === items.length - 1 ? MARI : WHITE)}>{t}</div></Rise>
            </React.Fragment>
          );
        })}
      </div>
    </Left>
  );
};

const Define: React.FC<P> = ({p}) => (
  <Left>
    <Rise d={0}><Tag style={{marginBottom: 20}}>{p.head ?? 'अर्थ'}</Tag></Rise>
    <Rise d={4}><div style={K(fitK([p.word], 240))}>{p.word}</div></Rise>
    <Bar d={16} w={200} style={{margin: '34px 0 28px'}} />
    <Rise d={20}><div style={{...M(58, 0.95), maxWidth: 1300}}>{p.meaning}</div></Rise>
  </Left>
);

const ListCard: React.FC<P> = ({p}) => {
  const f = useCurrentFrame(); const items: string[] = p.items;
  const size = Math.min(96, fitK(items, 96), Math.floor(720 / items.length));
  return (
    <Left>
      {items.map((t, k) => {
        // a continued list (p.cont) is already on screen: nothing re-enters, only the highlight moves
        const d = p.lit === k ? 6 : p.lit !== undefined ? 0 : k * 12;
        const lit = p.lit === undefined || p.lit === k || p.lit === -1;
        const o = interpolate(f, [0, 10], [p.cont ? (lit ? 0.4 : 1) : 1, lit ? 1 : 0.4], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return (
          <div key={k} style={{display: 'flex', gap: 34, alignItems: 'center', margin: '14px 0', opacity: p.lit === undefined ? 1 : o}}>
            <div style={{width: 20, height: 20, background: p.open ? 'transparent' : MARI, border: `4px solid ${MARI}`, flexShrink: 0, opacity: p.cont ? 1 : pr(f, d, 12)}} />
            <Rise d={d} skip={p.cont}><div style={K(size, lit && p.lit !== undefined ? MARI : WHITE)}>{t}</div></Rise>
          </div>
        );
      })}
      {p.note && <Rise d={30} style={{marginTop: 34}}><div style={M(40)}>{p.note}</div></Rise>}
    </Left>
  );
};

const Steps: React.FC<P> = ({p}) => {
  const items: string[] = p.items.slice(0, p.show); const words = p.words as string[] | undefined;
  return (
    <Left>
      {items.map((t, k) => {
        const d = p.show === 5 && k < 3 ? 0 : (k - (p.show === 5 ? 3 : 0)) * 10 + 2;
        return (
          <div key={k} style={{display: 'flex', alignItems: 'center', gap: 40, margin: '14px 0'}}>
            <Rise d={d}><div style={{...K(90, MARI), width: 70}}>{k + 1}</div></Rise>
            <Rise d={d + 3}><div style={M(58, 0.95)}>{t}</div></Rise>
          </div>
        );
      })}
      {words && <div style={{display: 'flex', gap: 60, marginTop: 40, marginLeft: 110}}>{words.map((w, k) => <Rise key={k} d={40 + k * 8}><div style={K(90, MARI)}>{w}</div></Rise>)}</div>}
    </Left>
  );
};

const Figure: React.FC<P> = ({p}) => {
  const unit = String(p.unit ?? '');
  return (
    <Left>
      <div style={{...K(330), whiteSpace: 'nowrap'}}><Count num={p.num} d={4} /></div>
      {unit && <Rise d={12}><div style={K(fitK([unit], 120), MARI)}>{unit}</div></Rise>}
      {p.sub && <div style={{display: 'flex', alignItems: 'center', gap: 22, marginTop: 40}}>
        <Bar d={22} w={60} />
        <Rise d={24}><div style={M(40, 0.85)}>{p.sub}</div></Rise>
      </div>}
    </Left>
  );
};

const Split: React.FC<P> = ({p}) => {
  const size = fitK([p.left[0], p.right[0]], 150, 700);
  return (
    <AbsoluteFill style={{flexDirection: 'row', alignItems: 'center', padding: '0 150px', color: WHITE}}>
      {[p.left, p.right].map((c: string[], k: number) => (
        <div key={k} style={{flex: 1, paddingLeft: k ? 100 : 0}}>
          <Rise d={6 + k * 14}><div style={K(size, k ? MARI : WHITE)}>{c[0]}</div></Rise>
          <Rise d={14 + k * 14} style={{marginTop: 22}}><div style={M(46)}>{c[1]}</div></Rise>
        </div>
      ))}
      <Bar d={2} w={440} h={3} vertical color="rgba(255,255,255,.35)" style={{position: 'absolute', left: 960, top: 320}} />
    </AbsoluteFill>
  );
};

const Statement: React.FC<P> = ({p}) => (
  <Left>
    <div style={{...K(p.text.length > 80 ? 84 : 104), lineHeight: 1.12, maxWidth: 1500}}><Read text={p.text} d={2} gap={0.2} /></div>
  </Left>
);

// a part of a whole: the whole bar fills, then the part fills to its share
const Fraction: React.FC<P> = ({p}) => {
  const f = useCurrentFrame();
  const a = pr(f, 8, 30); const b = interpolate(f, [44, 84], [0, p.frac], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const bar = (share: number, label: string, color: string, d: number) => (
    <Rise d={d} style={{marginBottom: 50}}>
      <div style={{...M(44), marginBottom: 16}}>{label}</div>
      <div style={{width: 1300, height: 40, background: 'rgba(255,255,255,.12)'}}><div style={{width: `${share * 100}%`, height: '100%', background: color}} /></div>
    </Rise>
  );
  return (
    <Left>
      {p.kicker && <Rise d={0}><Tag style={{marginBottom: 40}}>{p.kicker}</Tag></Rise>}
      {bar(a, p.whole, WHITE, 2)}
      {bar(b, p.part, MARI, 30)}
      {p.sub && <Rise d={80}><div style={K(96, MARI)}>{p.sub}</div></Rise>}
    </Left>
  );
};

// two journeys on one clock: both start together, the short one stops, the long one keeps going
const Race: React.FC<P> = ({p}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const max = Math.max(...p.hours);
  const run = interpolate(f, [12, Math.max(40, durationInFrames * 0.75)], [0, max], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad)});
  return (
    <Left>
      {p.labels.map((label: string, k: number) => {
        const h = Math.min(run, p.hours[k]); const c = k ? MARI : WHITE;
        return (
          <Rise key={k} d={k * 8} style={{marginBottom: 70}}>
            <div style={{display: 'flex', justifyContent: 'space-between', width: 1500, marginBottom: 18}}>
              <span style={K(90, c)}>{label}</span><span style={K(90, c)}>{Math.floor(h)} {p.unit}</span>
            </div>
            <div style={{width: 1500, height: 22, background: 'rgba(255,255,255,.12)'}}><div style={{height: '100%', width: `${(h / max) * 100}%`, background: c}} /></div>
          </Rise>
        );
      })}
    </Left>
  );
};

// the same place, then and now: a line sweeps across and the later picture replaces the earlier one
const Wipe: React.FC<P> = ({p, slug}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig();
  const w = interpolate(f, [durationInFrames * 0.22, durationInFrames * 0.6], [0, 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
  const sc = interpolate(f, [0, durationInFrames], [1.04, 1.12]);
  const img = (name: string) => <Img src={staticFile(`${slug}/frames/${name}.jpg`)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc})`}} />;
  const tag = (text: string, side: 'left' | 'right', o: number) => (
    <div style={{position: 'absolute', top: 80, [side]: 90, opacity: o, background: 'rgba(0,0,0,.7)', padding: '14px 26px 8px'}}><Tag color={MARI}>{text}</Tag></div>
  );
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {img(p.before)}
      <AbsoluteFill style={{clipPath: `inset(0 ${100 - w}% 0 0)`}}>{img(p.after)}</AbsoluteFill>
      {w > 0 && w < 100 && <div style={{position: 'absolute', top: 0, bottom: 0, left: `${w}%`, width: 6, background: MARI}} />}
      {tag(p.labels[0], 'left', interpolate(w, [0, 30], [1, 0], {extrapolateRight: 'clamp'}))}
      {tag(p.labels[1], 'right', interpolate(w, [60, 100], [0, 1], {extrapolateLeft: 'clamp'}))}
    </AbsoluteFill>
  );
};

// the cards with a Cinema design; any other type falls back to the classic card on the classic backdrop
export const CINEMA_TYPES: Record<string, React.FC<P>> = {
  title: Title, question: Question, date: DateCard, label: Label, source: Source, quote: Quote, words: WordsCard, morph: Morph,
  stamp: Stamp, blanks: Blanks, flow: Flow, define: Define, list: ListCard, steps: Steps, figure: Figure, split: Split,
  statement: Statement, fraction: Fraction, race: Race, wipe: Wipe,
};


// ---------- overlays on pictures (25 Dec 2026, from the English hits: Eons names what we see, Stefan Milo pops the key
// number as it is said). Soft fades only: a fast rise of text over a picture reads as a jump (check_glitches). ----------
const soft = (f: number, dur: number, len = 14) =>
  Math.min(interpolate(f, [0, len], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}), interpolate(f, [dur - len, dur], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));

// the place (and year) of what the picture shows, bottom left, in clean caps
export const ShotLabel: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig(); const a = soft(f, durationInFrames);
  return (
    <div style={{position: 'absolute', left: 90, bottom: 92, opacity: a, transform: `translateY(${(1 - a) * 8}px)`}}>
      <div style={{width: 70, height: 4, background: MARI, marginBottom: 14}} />
      <div style={{fontFamily: 'Khand', fontWeight: 700, fontSize: 46, letterSpacing: 4, color: WHITE, textShadow: '0 3px 18px rgba(0,0,0,.9)', whiteSpace: 'nowrap'}}>{text.toUpperCase()}</div>
    </div>
  );
};

// a key number as it is spoken, right of centre: the number in marigold, what it counts under it
export const NumberPop: React.FC<{text: string; sub?: string}> = ({text, sub}) => {
  const f = useCurrentFrame(); const {durationInFrames} = useVideoConfig(); const a = soft(f, durationInFrames, 12);
  return (
    <div style={{position: 'absolute', right: 120, top: 360, opacity: a, transform: `scale(${0.97 + 0.03 * a})`, transformOrigin: 'right center', textAlign: 'right'}}>
      <div style={{fontFamily: 'Khand', fontWeight: 700, fontSize: 150, lineHeight: 1, color: MARI, textShadow: '0 6px 30px rgba(0,0,0,.85)', whiteSpace: 'nowrap'}}>{text}</div>
      {sub && <div style={{fontFamily: 'Khand', fontWeight: 700, fontSize: 46, letterSpacing: 2, color: WHITE, marginTop: 6, textShadow: '0 3px 18px rgba(0,0,0,.9)', whiteSpace: 'nowrap'}}>{sub.toUpperCase()}</div>}
    </div>
  );
};
