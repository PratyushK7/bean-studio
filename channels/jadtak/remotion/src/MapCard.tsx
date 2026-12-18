import React, {useMemo} from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {geoMercator, geoPath, geoGraticule10} from 'd3-geo';
import {feature} from 'topojson-client';
import world from 'world-atlas/countries-50m.json';
import {FONT_BODY, FONT_HEAD, Grade, INK} from './theme';

// Real outlines (Natural Earth via world-atlas), cropped to the North Indian plains and hills so no disputed border is in frame.
// Positions are approximate city coordinates; the Akbarpur village is only "near Agra, about 35 km" in the thesis,
// so it is shown as a ring, not a pin.
const PLACES: Record<string, any[]> = {
  agra: [78.01, 27.18, 'आगरा'], nainital: [79.46, 29.38, 'नैनीताल इलाक़ा'], kanpur: [80.33, 26.45, 'कानपुर (पनकी), 1961', 1],
  shimla: [77.17, 31.10, 'शिमला, 1966'], lucknow: [80.95, 26.85, 'लखनऊ, 1967'], delhi: [77.21, 28.61, 'दिल्ली, 1971'], vrindavan: [77.70, 27.58, 'वृंदावन'],
};
const SETS: Record<string, {pins: string[]; focus: [number, number]; zoom: [number, number]; note?: string; list?: string[]}> = {
  agra: {pins: ['agra'], focus: [78.01, 27.18], zoom: [1, 1.9]},
  nainital: {pins: ['nainital'], focus: [79.46, 29.38], zoom: [1, 1.7], list: ['हनुमानगढ़ी', 'भूमियाधर', 'काकड़ीघाट', 'कैंची']},
  temples: {pins: ['nainital', 'kanpur', 'shimla', 'lucknow', 'delhi', 'vrindavan'], focus: [79.0, 28.7], zoom: [1.25, 1]},
};
const W = 1920, H = 1080;
// A script line can also bring its own map (jadtak-documentary skill):
//   {"places": [[lon, lat, "label", below?], ...], "focus": [lon, lat], "zoom": [from, to], "bbox": [[west, south], [east, north]],
//    "ring": {"at": [lon, lat], "km": 35}, "caption": {"title": "...", "text": "..."}}
// Keep the bbox inside regions whose borders are not contested, as the default crop does.

export const MapCard: React.FC<{p: any; g: Grade}> = ({p, g}) => {
  const f = useCurrentFrame(); const {fps, durationInFrames} = useVideoConfig();
  const places: Record<string, any[]> = p.places ? Object.fromEntries(p.places.map((pl: any[], k: number) => [`p${k}`, pl])) : PLACES;
  const set = p.places ? {pins: Object.keys(places), focus: p.focus || p.places[0].slice(0, 2), zoom: p.zoom || [1, 1.4], list: undefined} : SETS[p.kind];
  const [[w, so], [e, n]] = p.bbox || [[76.2, 25.6], [82.0, 31.9]];
  const {countries, proj} = useMemo(() => {
    const fc = feature(world as any, (world as any).objects.countries) as any;
    const proj = geoMercator().fitExtent([[0, 0], [W, H]], {type: 'Feature', geometry: {type: 'Polygon', coordinates: [[[w, so], [w, n], [e, n], [e, so], [w, so]]]}} as any);
    return {countries: fc.features, proj};
  }, [w, so, e, n]);
  const path = geoPath(proj);
  const t = interpolate(f, [0, durationInFrames], [0, 1], {easing: Easing.inOut(Easing.cubic)});
  const z = set.zoom[0] + (set.zoom[1] - set.zoom[0]) * t;
  const [fx, fy] = proj(set.focus) as [number, number];
  const tf = `translate(${W / 2}px, ${H / 2}px) scale(${z}) translate(${-fx}px, ${-fy}px)`;
  const india = countries.filter((c: any) => c.id === '356');
  const others = countries.filter((c: any) => c.id !== '356');
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <svg width={W} height={H} style={{transform: tf, transformOrigin: '0 0'}}>
        <defs>
          <pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" stroke="#6a5a40" strokeWidth="1.2" opacity="0.35" /></pattern>
        </defs>
        <path d={path(geoGraticule10()) || ''} fill="none" stroke="#6a5a40" strokeWidth={0.8 / z} opacity={0.25} />
        {others.map((c: any, k: number) => <path key={k} d={path(c) || ''} fill="url(#hatch)" stroke="#6a5a40" strokeWidth={1.5 / z} opacity={0.7} />)}
        {india.map((c: any, k: number) => <path key={k} d={path(c) || ''} fill={`${g.accent}26`} stroke={INK} strokeWidth={2.2 / z} />)}
        {set.pins.map((key, k) => {
          const [lon, lat, name, below] = places[key] as any; const [x, y] = proj([lon, lat]) as [number, number];
          const s = spring({frame: f - 10 - k * 14, fps, config: {damping: 10}});
          const r = 14 / z;
          return (
            <g key={key} opacity={Math.min(1, s * 2)}>
              <circle cx={x} cy={y} r={r * (1 + 2.5 * (1 - s))} fill="none" stroke="#a8321e" strokeWidth={3 / z} opacity={1 - s} />
              <circle cx={x} cy={y} r={r * s} fill="#a8321e" stroke="#fff4dc" strokeWidth={3 / z} />
              <text x={x + 24 / z} y={y + (below ? 60 : 14) / z} fontFamily={FONT_HEAD} fontSize={44 / z} fontWeight={600} fill={INK} stroke="#f3e6c8" strokeWidth={6 / z} paintOrder="stroke">{name}</text>
            </g>
          );
        })}
        {(p.kind === 'agra' || p.ring) && (() => {
          const [rl, rt] = p.ring ? p.ring.at : [78.01, 27.18]; const deg = p.ring ? p.ring.km / (111.3 * Math.cos((rt * Math.PI) / 180)) : 0.355;
          const [x, y] = proj([rl, rt]) as [number, number]; const [x2] = proj([rl + deg, rt]) as [number, number];
          const r = (x2 - x) * interpolate(f, [30, 60], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          return <circle cx={x} cy={y} r={r} fill="#a8321e10" stroke="#a8321e" strokeWidth={3 / z} strokeDasharray={`${12 / z} ${10 / z}`} />;
        })()}
      </svg>
      {p.kind === 'agra' && <Caption g={g} delay={50} title="अकबरपुर" text="आगरा के पास" />}
      {set.list && <Caption g={g} delay={36} title="नैनीताल इलाक़ा" text={set.list.join(' · ')} />}
      {p.caption && <Caption g={g} delay={40} title={p.caption.title} text={p.caption.text} />}
    </AbsoluteFill>
  );
};

const Caption: React.FC<{g: Grade; delay: number; title: string; text: string}> = ({g, delay, title, text}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - delay, fps, config: {damping: 18}});
  return (
    <div style={{position: 'absolute', right: 90, bottom: 110, background: '#1a120cdd', color: '#f6ecd6', padding: '28px 44px', borderLeft: `6px solid ${g.accent}`, borderRadius: 8, opacity: s, transform: `translateX(${(1 - s) * 40}px)`, maxWidth: 820}}>
      <div style={{fontFamily: FONT_HEAD, fontSize: 56, fontWeight: 600}}>{title}</div>
      <div style={{fontFamily: FONT_BODY, fontSize: 38, marginTop: 6}}>{text}</div>
    </div>
  );
};
