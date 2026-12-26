import React from 'react';
import {AbsoluteFill, Audio, Freeze, Img, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {Backdrop, FilmLayer, Surface} from './Backdrop';
import {CARD_TYPES} from './Cards';
import {CINEMA_TYPES, CinemaBackdrop, NumberPop, ShotLabel} from './Cinema';
import {MapCard} from './MapCard';
import {MOTION_TYPES} from './Motion';
import {CREAM, FONT_BODY, FONT_HEAD, Grade, GRADES} from './theme';

export type Overlay = {f: number; dur: number; kind: 'label' | 'pop'; text: string; sub?: string};
export type Shot = {i: number; from: number; dur: number; type: string; props: any; bg: string; text?: string; chapter?: {n: number; title: string}; overlays?: Overlay[]};
export type Look = 'classic' | 'cinema';  // cinema: the owner's pick of 21 Dec 2026 (Cinema.tsx); classic: the first three videos
export type Timeline = {fps: number; total: number; shots: Shot[]; music?: boolean; sfx?: boolean; voice?: string; latin?: boolean};  // latin: Hinglish on screen
const OVERLAP = 16; // frames of cross-dissolve into the next shot
const EXIT = 10;    // a card's words and paper fade out over its last frames, so the next shot dissolves in over a clean background

// the same card again with only the highlight moved on (the list of 4, 5, 11, 15 October): it continues, it doesn't re-enter
const STEP_KEYS = ['lit', 'show', 'fresh'];
const sameCard = (a?: Shot, b?: Shot) => !!a && !!b && a.type !== 'still' && a.type === b.type &&
  JSON.stringify({...a.props, ...Object.fromEntries(STEP_KEYS.map((k) => [k, 0]))}) === JSON.stringify({...b.props, ...Object.fromEntries(STEP_KEYS.map((k) => [k, 0]))});

const SURFACE: Record<string, Surface> = {quote: 'paper', source: 'archive', blanks: 'paper', stamp: 'archive', date: 'stage', figure: 'stage', define: 'stage', title: 'stage', question: 'stage', map: 'parchment'};

// Ken Burns, kept simple (the owner's call: any other movement looked abrupt): each picture only zooms, in or out by turns,
// at one steady speed for every picture (RATE of scale per second, so a short picture doesn't rush), centred, no panning.
const RATE = 0.01, MIN_ZOOM = 0.04, MAX_ZOOM = 0.14;

// a picture with a slow zoom; a real photograph shows its credit (p.tag), an illustration shows nothing
const Still: React.FC<{slug: string; p: any; g: Grade; at?: number}> = ({slug, p, g}) => {
  const f = useCurrentFrame(); const {durationInFrames, fps} = useVideoConfig();
  const amount = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, (durationInFrames / fps) * RATE));
  const t = interpolate(f, [0, durationInFrames], [0, 1], {extrapolateRight: 'clamp'});
  const sc = p.dir % 2 === 0 ? 1.02 + amount * t : 1.02 + amount * (1 - t);
  const x = 0, y = 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <Img src={staticFile(`${slug}/frames/${p.src}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${sc}) translate(${x}%, ${y}%)`}} />
      <AbsoluteFill style={{background: `linear-gradient(0deg, ${g.deep}66 0%, transparent 35%), radial-gradient(ellipse at 50% 50%, transparent 60%, ${g.deep}88 100%)`}} />
      {p.tag && <div style={{position: 'absolute', left: 48, bottom: 44, fontFamily: FONT_BODY, fontSize: 24, color: CREAM, opacity: 0.8}}>{p.tag}</div>}
    </AbsoluteFill>
  );
};

const ShotView: React.FC<{slug: string; s: Shot; g: Grade; first: boolean; cont?: boolean; exit?: boolean; look?: Look}> = ({slug, s, g, first, cont, exit, look}) => {
  const f = useCurrentFrame();
  const fade = first ? 1 : interpolate(f, [0, OVERLAP], [0, 1], {extrapolateRight: 'clamp', easing: Easing.inOut(Easing.sin)});
  const out = exit ? interpolate(f, [s.dur - EXIT, s.dur], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.quad)}) : 1;
  let body: React.ReactNode;
  if (s.type === 'still') body = <Still slug={slug} p={s.props} g={g} at={s.from} />;
  else if (MOTION_TYPES[s.type]) { const M = MOTION_TYPES[s.type]; body = <M p={s.props} text={s.text} />; }   // a code-made motion scene (Motion.tsx)
  else if (look === 'cinema' && CINEMA_TYPES[s.type]) {
    // the picture stays while the words fade out, so the next shot dissolves in over the scene, not over black
    const Card = CINEMA_TYPES[s.type];
    body = (
      <AbsoluteFill>
        <CinemaBackdrop slug={slug} bg={s.bg} type={s.type} />
        <AbsoluteFill style={{opacity: out}}><Card p={cont ? {...s.props, cont: true} : s.props} slug={slug} bg={s.bg} /></AbsoluteFill>
      </AbsoluteFill>
    );
  } else {
    const surface = SURFACE[s.type] || 'scene';
    const Card = CARD_TYPES[s.type] || CARD_TYPES.statement;
    body = (
      <AbsoluteFill>
        <Backdrop slug={slug} bg={s.bg} grade={g} surface={surface} seed={s.i} />
        <AbsoluteFill style={{opacity: out}}>
          {s.type === 'map' ? <MapCard p={s.props} g={g} /> : <Card p={cont ? {...s.props, cont: true} : s.props} g={g} seed={s.i} slug={slug} />}
        </AbsoluteFill>
      </AbsoluteFill>
    );
  }
  return <AbsoluteFill style={{opacity: fade}}>{body}</AbsoluteFill>;
};

const ChapterBumper: React.FC<{n: number; title: string; g: Grade; latin?: boolean}> = ({n, title, g, latin}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 20}});
  const out = interpolate(f, [durationInFrames - 15, durationInFrames], [1, 0], {extrapolateLeft: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 80, top: 70, opacity: s * out, transform: `translateX(${(1 - s) * -30}px)`}}>
      <div style={{fontFamily: FONT_BODY, fontSize: 32, color: g.accent}}>{latin ? (n === 0 ? 'Shuruaat' : `Adhyay ${n}`) : n === 0 ? 'शुरुआत' : `अध्याय ${n}`}</div>
      <div style={{width: 120 * s, height: 3, background: g.accent, margin: '10px 0'}} />
      <div style={{fontFamily: FONT_HEAD, fontSize: 52, fontWeight: 600, color: CREAM, textShadow: '0 4px 20px #000c'}}>{title}</div>
    </div>
  );
};

export const Doc: React.FC<{slug: string; timeline: Timeline; look?: Look}> = ({slug, timeline, look = 'classic'}) => {
  let ch = 0;
  const graded = timeline.shots.map((s) => { if (s.chapter) ch = s.chapter.n; return {s, g: GRADES[ch % GRADES.length]}; });
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {graded.map(({s, g}, k) => (
        <Sequence key={s.i} from={s.from} durationInFrames={s.dur + OVERLAP} name={`L${s.i} ${s.type}`}>
          <ShotView slug={slug} s={s} g={g} first={k === 0} cont={sameCard(graded[k - 1]?.s, s)} exit={!sameCard(s, graded[k + 1]?.s)} look={look} />
        </Sequence>
      ))}
      {/* labels and number pops over the pictures (make_timeline.py puts them at the frame their words are said) */}
      {look === 'cinema' && timeline.shots.flatMap((s) => s.overlays || []).map((o, k) => (
        <Sequence key={`o${k}`} from={o.f} durationInFrames={o.dur} name={`${o.kind} ${o.text}`}>
          {o.kind === 'label' ? <ShotLabel text={o.text} /> : <NumberPop text={o.text} sub={o.sub} />}
        </Sequence>
      ))}
      {/* no chapter names on screen in the Cinema look (25 Dec 2026, the owner: "Shuruaat" and "Adhyay n" looked
          unprofessional); chapters live in the YouTube description. The published classic videos keep their bumpers. */}
      {look !== 'cinema' && graded.filter(({s}) => s.chapter).map(({s, g}) => (
        <Sequence key={`c${s.i}`} from={s.from + 10} durationInFrames={110} name={`chapter ${s.chapter!.n}`}>
          <ChapterBumper n={s.chapter!.n} title={s.chapter!.title} g={g} latin={timeline.latin} />
        </Sequence>
      ))}
      <FilmLayer clean={look === 'cinema'} />
      <Audio src={staticFile(`${slug}/${timeline.voice ?? 'narration.mp3'}`)} />
      {timeline.music && <Audio src={staticFile(`${slug}/music.mp3`)} />}
      {timeline.sfx && <Audio src={staticFile(`${slug}/sfx.mp3`)} />}
    </AbsoluteFill>
  );
};

// review sheet: one frame per chosen shot, frozen part-way into it
export const Sampler: React.FC<{slug: string; timeline: Timeline; pick: number[]; at: number; look?: Look}> = ({slug, timeline, pick, at, look = 'classic'}) => {
  const f = useCurrentFrame();
  let ch = 0; const gr: Record<number, Grade> = {};
  timeline.shots.forEach((s) => { if (s.chapter) ch = s.chapter.n; gr[s.i] = GRADES[ch % GRADES.length]; });
  const s = timeline.shots.find((x) => x.i === pick[Math.min(f, pick.length - 1)])!;
  return (
    <AbsoluteFill>
      <Freeze frame={Math.min(Math.round(s.dur * at), s.dur - 1)}>
        <Sequence durationInFrames={s.dur + OVERLAP}><ShotView slug={slug} s={s} g={gr[s.i]} first look={look} /></Sequence>
      </Freeze>
      <FilmLayer clean={look === 'cinema'} />
    </AbsoluteFill>
  );
};
