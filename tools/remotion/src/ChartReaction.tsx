// TradeVed chart + reaction reel. Same spec shape as tools/make_reel.py, so one JSON drives either renderer.
import React from 'react';
import {AbsoluteFill, Audio, Img, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const C = {bg: '#000', white: '#fff', green: '#26A65B', red: '#EF5350', teal: '#26A69A', amber: '#F5B700',
  grey: '#8A8A8A', panel: '#131722', grid: '#1E2230', axis: '#787B86', title: '#D1D4DC'};
const COL: Record<string, string> = {g: C.green, r: C.red, y: C.amber, w: C.white, m: C.grey, t: C.teal};

type Seg = {n: number; drift?: number; vol?: number; gap?: number};
export type ReelProps = {
  headline: string; teaser?: string; source?: string; handle?: string; duration: number;
  draw_until?: number; reveal_at?: number;
  chart: {title?: string; seed?: number; segments: Seg[]; day_labels?: [number, string][];
    annotations?: {at: number; text: string; dy?: number; dx?: number; after?: number; size?: number; colour?: string}[];
    illustrative?: boolean};
  reveal: {label: string; photo: string; focus?: [number, number]; colour_base?: string};
};

export const defaultProps: ReelProps = {
  headline: "POV: you didn't panic-sell during Nifty's {r|3-day fall}",
  teaser: 'wait for Monday…',
  source: 'Gift Nifty +0.7% premium, 7:35 AM · 7 Dec 2026',
  duration: 8,
  chart: {title: 'NIFTY 50 · 30m', seed: 11,
    segments: [{n: 6, drift: 0.12, vol: 0.12}, {n: 44, drift: -0.16, vol: 0.14}, {n: 8, drift: 0.06, vol: 0.08}, {n: 7, drift: 0.05, vol: 0.08, gap: 0.9}],
    day_labels: [[3, 'Tue'], [17, 'Wed'], [31, 'Thu'], [45, 'Fri'], [60, 'Mon']],
    annotations: [{at: 59, text: 'GIFT NIFTY: GAP-UP', dy: 120, dx: -40, after: 58, size: 30}]},
  reveal: {label: 'Gift Nifty on Monday morning:', photo: 'celebrating_friend.jpg', focus: [0.55, 0.3]},
};

// --- seeded PRNG + gaussian (deterministic per seed)
const mulberry = (a: number) => () => {a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296;};
const series = (segs: Seg[], seed = 7) => {
  const r = mulberry(seed); const g = (s: number) => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(2 * Math.PI * r()) * s;
  let p = 100; const out: {o: number; h: number; l: number; c: number}[] = [];
  for (const s of segs) { p *= 1 + (s.gap ?? 0) / 100; const v = s.vol ?? 0.3;
    for (let i = 0; i < s.n; i++) { const o = p; const c = o * (1 + ((s.drift ?? 0) + g(v)) / 100);
      out.push({o, c, h: Math.max(o, c) * (1 + Math.abs(g(v * 0.5)) / 100), l: Math.min(o, c) * (1 - Math.abs(g(v * 0.5)) / 100)}); p = c; } }
  return out;
};

// {g|word} markup -> spans
const Rich: React.FC<{text: string; base?: string}> = ({text, base = C.white}) => {
  const parts: React.ReactNode[] = []; const re = /\{([a-z])\|([^}]*)\}/g; let last = 0; let m; let k = 0;
  while ((m = re.exec(text))) { if (m.index > last) parts.push(<span key={k++} style={{color: base}}>{text.slice(last, m.index)}</span>);
    parts.push(<span key={k++} style={{color: COL[m[1]] ?? base}}>{m[2]}</span>); last = m.index + m[0].length; }
  if (last < text.length) parts.push(<span key={k++} style={{color: base}}>{text.slice(last)}</span>);
  return <>{parts}</>;
};

const fontFaces = `
@font-face{font-family:'InterBlack';src:url(${staticFile('Inter-Black.otf')});}
@font-face{font-family:'InterBold';src:url(${staticFile('Inter-Bold.otf')});}
@font-face{font-family:'InterMedium';src:url(${staticFile('Inter-Medium.otf')});}`;

export const ChartReaction: React.FC<ReelProps> = (p) => {
  const frame = useCurrentFrame(); const {fps, width} = useVideoConfig(); const t = frame / fps;
  const drawUntil = p.draw_until ?? 3.6; const revealAt = p.reveal_at ?? 4.0;
  const candles = React.useMemo(() => series(p.chart.segments, p.chart.seed ?? 7), [p.chart]);
  const n = candles.length;
  const upto = t >= drawUntil ? n : Math.min(n, Math.max(1, Math.floor(n * Math.pow(t / drawUntil, 0.9)) + 1));
  const box = {x: 32, y: 450, w: width - 64, h: 700};
  const pad = {l: 28, r: 40, t: 110, b: 50};
  const hi = Math.max(...candles.map((c) => c.h)); const lo = Math.min(...candles.map((c) => c.l)); const rng = hi - lo || 1;
  const step = (box.w - pad.l - pad.r) / n; const body = Math.max(3, step * 0.62);
  const Y = (v: number) => box.h - pad.b - ((v - lo) / rng) * (box.h - pad.t - pad.b);
  const photoTop = box.y + box.h + 24 + 86; const photoH = 1920 - 80 - photoTop;
  const pop = spring({frame: frame - Math.round(revealAt * fps), fps, config: {damping: 9, stiffness: 160}});
  const sinceReveal = frame - Math.round(revealAt * fps);
  const flash = sinceReveal < 0 ? 0 : interpolate(sinceReveal, [0, 1, 3], [0.55, 0.25, 0], {extrapolateRight: 'clamp'});
  const tickFrames = Array.from({length: Math.round(drawUntil * fps)}, (_, f) => f).filter((f) => f % 4 === 0);
  const focus = p.reveal.focus ?? [0.5, 0.35];

  return (
    <AbsoluteFill style={{background: C.bg}}>
      <style>{fontFaces}</style>
      <div style={{position: 'absolute', left: 50, right: 50, top: 150, height: 270, display: 'flex', alignItems: 'flex-end',
        justifyContent: 'center', textAlign: 'center', fontFamily: 'InterBlack', fontSize: 74, lineHeight: 1.14, color: C.white}}>
        <div><Rich text={p.headline} /></div>
      </div>
      <svg style={{position: 'absolute', left: box.x, top: box.y}} width={box.w} height={box.h}>
        <rect width={box.w} height={box.h} fill={C.panel} />
        {[1, 2, 3, 4, 5].map((i) => <line key={'h' + i} x1={0} x2={box.w} y1={(box.h * i) / 6} y2={(box.h * i) / 6} stroke={C.grid} />)}
        {Array.from({length: 11}, (_, i) => i + 1).map((i) => <line key={'v' + i} y1={0} y2={box.h} x1={(box.w * i) / 12} x2={(box.w * i) / 12} stroke={C.grid} />)}
        <text x={26} y={52} fill={C.title} style={{fontFamily: 'InterBold', fontSize: 30}}>{p.chart.title}</text>
        {(p.chart.illustrative ?? true) && <text x={26} y={82} fill={C.axis} style={{fontFamily: 'InterMedium', fontSize: 19}}>Illustrative chart</text>}
        {candles.slice(0, upto).map((c, i) => { const cx = pad.l + step * (i + 0.5); const col = c.c >= c.o ? C.teal : C.red;
          const top = Math.min(Y(c.o), Y(c.c)); const h = Math.max(2, Math.abs(Y(c.o) - Y(c.c)));
          return <g key={i}><line x1={cx} x2={cx} y1={Y(c.h)} y2={Y(c.l)} stroke={col} strokeWidth={2} />
            <rect x={cx - body / 2} y={top} width={body} height={h} fill={col} /></g>; })}
        {(p.chart.day_labels ?? []).map(([i, lab]) => <text key={lab} x={pad.l + step * (i + 0.5)} y={box.h - 16} textAnchor="middle"
          fill={C.axis} style={{fontFamily: 'InterMedium', fontSize: 17}}>{lab}</text>)}
        {(p.chart.annotations ?? []).filter((a) => upto >= (a.after ?? 0)).map((a) => <text key={a.text}
          x={pad.l + step * (Math.min(a.at, n - 1) + 0.5) + (a.dx ?? 0)} y={Y(candles[Math.min(a.at, n - 1)].h) - (a.dy ?? 60)}
          textAnchor="middle" fill={COL[a.colour ?? 'g']} style={{fontFamily: 'InterBlack', fontSize: a.size ?? 26}}>{a.text}</text>)}
      </svg>
      {t < revealAt && p.teaser && <div style={{position: 'absolute', top: photoTop + photoH / 2 - 40, width: '100%', textAlign: 'center',
        fontFamily: 'InterBlack', fontSize: 52, color: `rgba(150,150,150,${0.55 + 0.45 * Math.abs(((t * 1.6) % 2) - 1)})`}}>{p.teaser}</div>}
      {t >= revealAt && <>
        <div style={{position: 'absolute', top: box.y + box.h + 24, height: 80, width: '100%', display: 'flex', alignItems: 'center',
          justifyContent: 'center', fontFamily: 'InterBlack', fontSize: 52}}><Rich text={p.reveal.label} base={COL[p.reveal.colour_base ?? 'g']} /></div>
        <div style={{position: 'absolute', top: photoTop, height: photoH, width: '100%', overflow: 'hidden'}}>
          <Img src={staticFile(p.reveal.photo)} style={{width: '100%', height: '100%', objectFit: 'cover',
            objectPosition: `${focus[0] * 100}% ${focus[1] * 100}%`, transform: `scale(${0.82 + 0.18 * pop})`}} />
        </div>
      </>}
      <AbsoluteFill style={{background: 'white', opacity: flash}} />
      <div style={{position: 'absolute', bottom: 0, height: 80, width: '100%', display: 'flex', alignItems: 'center',
        justifyContent: 'space-between', padding: '0 36px', boxSizing: 'border-box'}}>
        <span style={{fontFamily: 'InterBold', fontSize: 28, color: C.white}}>{p.handle ?? '@tradeved.meme'}</span>
        <span style={{fontFamily: 'InterMedium', fontSize: 20, color: C.grey}}>{p.source}</span>
      </div>
      {tickFrames.map((f) => <Sequence key={f} from={f} durationInFrames={3}><Audio src={staticFile('tick.wav')} volume={0.35} /></Sequence>)}
      <Sequence from={Math.round((revealAt - 0.45) * fps)}><Audio src={staticFile('whoosh.wav')} volume={0.8} /></Sequence>
      <Sequence from={Math.round(revealAt * fps)}><Audio src={staticFile('boom.wav')} /></Sequence>
    </AbsoluteFill>
  );
};
