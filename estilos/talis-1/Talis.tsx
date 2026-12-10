import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
const FPS = 30;
const NAVY = '#03081B', OURO = '#E0B84F';
type Txt = {t: number; peq?: string; gde?: string; gdeT?: number; peq2?: string; cont?: {n: number; suf: string; t0: number; ano?: boolean}};
export type Bloco = {de: number; ate: number; tipo: 'rosto' | 'card' | 'tabela' | 'final'; pb?: boolean; zoom?: boolean; icone?: string;
  txt?: Txt[]; titulo?: string; lista?: [number, string][]; cols?: [number, string][]};
export type TalisProps = {dur: number; video: string; blocos: Bloco[]; legTop?: number};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const ent = (t: number, a: number, d = 0.25) => interpolate(t, [a, a + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const ICO: Record<string, string> = {
  fone: 'M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z',
  planilha: 'M4 4h16v16H4zM4 9h16M4 14h16M10 4v16',
  moeda: 'M12 3a9 9 0 100 18 9 9 0 000-18zM15 9c0-1.1-1.3-2-3-2s-3 .9-3 2 1.3 2 3 2 3 .9 3 2-1.3 2-3 2-3-.9-3-2M12 5.5v13',
  porta: 'M6 21V4h10v17M16 7l3 1v13M12 12h.01M3 21h18',
  calc: 'M6 3h12v18H6zM8 6h8v3H8zM9 13h.01M12 13h.01M15 13h.01M9 17h.01M12 17h.01M15 17h.01',
  halter: 'M3 10v4M6 8v8M18 8v8M21 10v4M6 12h12',
  gota: 'M12 3c3 4.5 6 7.8 6 11a6 6 0 01-12 0c0-3.2 3-6.5 6-11z',
  hamburguer: 'M4 11a8 5 0 0116 0zM4 14h16M5 17h14a2 2 0 01-2 3H7a2 2 0 01-2-3z',
  coracao: 'M12 20s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.5-7 10-7 10z',
  livro: 'M12 6C10 4.5 7 4 3 4v14c4 0 7 .5 9 2 2-1.5 5-2 9-2V4c-4 0-7 .5-9 2zM12 6v14',
  alvo: 'M12 3a9 9 0 100 18 9 9 0 000-18zM12 7a5 5 0 100 10 5 5 0 000-10zM12 11a1 1 0 100 2 1 1 0 000-2z',
  papel: 'M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h5',
  presente: 'M4 10h16v4H4zM5 14h14v7H5zM12 10v11M12 10c-2-4-6-4-6-1 0 1 1 1 6 1zM12 10c2-4 6-4 6-1 0 1-1 1-6 1z',
  calendario: 'M4 6h16v14H4zM4 10h16M8 3v5M16 3v5',
  msg: 'M4 5h16v11H9l-5 4z',
  balanca: 'M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 006 0zM19 7l-3 7a3 3 0 006 0z',
  pessoa: 'M12 12a4 4 0 100-8 4 4 0 000 8zM4 21c0-4 3.6-6 8-6s8 2 8 6',
  caixa: 'M3 8l9-5 9 5v8l-9 5-9-5zM3 8l9 5 9-5M12 13v8',
  escudo: 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3zM8.5 12l2.5 2.5 4.5-5',
  link: 'M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1',
  pin: 'M12 21s-7-6.2-7-11.5A7 7 0 0119 9.5C19 14.8 12 21 12 21zM12 12a2.5 2.5 0 100-5 2.5 2.5 0 000 5z',
};
const Pal: React.FC<{s: string; t0: number; t: number; style: React.CSSProperties}> = ({s, t0, t, style}) => (
  <div style={style}>{s.split(' ').map((w, i) => { const a = ent(t, t0 + i * 0.07, 0.22); return <span key={i} style={{display: 'inline-block', opacity: a, filter: `blur(${(1 - a) * 8}px)`, transform: `translateY(${(1 - a) * 18}px)`, marginRight: '0.24em'}}>{w}</span>; })}</div>
);
const Cont: React.FC<{c: NonNullable<Txt['cont']>; t: number; style: React.CSSProperties}> = ({c, t, style}) => {
  const k = interpolate(t, [c.t0, c.t0 + 1.0], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <div style={{...style, opacity: ent(t, c.t0 - 0.1, 0.15), filter: `blur(${k < 1 ? 2 : 0}px)`}}>{c.ano ? Math.round(2000 + (c.n - 2000) * k) : Math.round(c.n * k).toLocaleString('pt-BR')}{c.suf}</div>;
};
const atual = (txt: Txt[] | undefined, t: number) => { let x: Txt | undefined; for (const y of txt || []) if (t >= y.t - 0.05) x = y; return x; };
const Fundo: React.FC<{icone?: string; k: number}> = ({icone, k}) => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 35%, #0B1B66 0%, ${NAVY} 75%)`}}>
    <AbsoluteFill style={{background: 'repeating-linear-gradient(135deg, rgba(255,255,255,0.045) 0 2px, transparent 2px 46px)'}} />
    {icone && <svg width={1100} height={1100} viewBox="0 0 24 24" fill="none" stroke="rgba(224,184,79,0.10)" strokeWidth={0.35} strokeLinecap="round" strokeLinejoin="round"
      style={{position: 'absolute', left: -180, top: 300, transform: `scale(${1.04 - 0.04 * k}) rotate(-8deg)`}}><path d={ICO[icone]} /></svg>}
  </AbsoluteFill>
);
const Card: React.FC<{b: Bloco; t: number}> = ({b, t}) => {
  const k = (t - b.de) / Math.max(0.5, b.ate - b.de);
  const x = atual(b.txt, t);
  return (
    <AbsoluteFill>
      <Fundo icone={b.icone} k={k} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', padding: '0 80px', textAlign: 'center', transform: `scale(${1.03 - 0.03 * ent(t, b.de, 0.5)})`}}>
        {b.titulo && <Pal s={b.titulo} t0={b.de + 0.05} t={t} style={{font: '800 46px/1.2 Montserrat', color: '#fff', textTransform: 'uppercase', marginBottom: 50}} />}
        {b.lista && b.lista.map(([t0, s], i) => t >= t0 - 0.05 && (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: 28, margin: '14px 0', opacity: ent(t, t0), transform: `translateY(${(1 - ent(t, t0)) * 24}px)`}}>
            <div style={{width: 70, height: 70, borderRadius: 35, border: `3px solid ${OURO}`, color: OURO, font: '800 38px Montserrat', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
            <div style={{font: 'italic 600 76px/1.1 Lora', color: '#fff', textAlign: 'left'}}>{s}</div>
          </div>))}
        {x && <div key={x.t}>
          {x.peq && <Pal s={x.peq} t0={x.t} t={t} style={{font: '800 50px/1.2 Montserrat', color: '#fff', textTransform: 'uppercase'}} />}
          {x.cont ? <Cont c={x.cont} t={t} style={{font: 'italic 600 150px/1.1 Lora', color: OURO, marginTop: 8}} />
            : x.gde && <Pal s={x.gde} t0={x.gdeT ?? x.t + 0.25} t={t} style={{font: 'italic 600 130px/1.08 Lora', color: OURO, marginTop: 8}} />}
          {x.peq2 && <Pal s={x.peq2} t0={x.t + 0.6} t={t} style={{font: '800 44px/1.2 Montserrat', color: 'rgba(255,255,255,0.85)', textTransform: 'uppercase', marginTop: 14}} />}
        </div>}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
const Tabela: React.FC<{b: Bloco; t: number}> = ({b, t}) => {
  const cols = (b.cols || []);
  return (
    <AbsoluteFill>
      <Fundo icone="planilha" k={0} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <div style={{font: '800 46px Montserrat', color: '#fff', textTransform: 'uppercase', marginBottom: 40}}>Faz essa <span style={{font: 'italic 600 80px Lora', color: OURO, textTransform: 'none'}}>conta</span></div>
        <div style={{width: 940, borderRadius: 28, background: 'rgba(255,255,255,0.06)', border: '2px solid rgba(255,255,255,0.14)', overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.5)'}}>
          <div style={{display: 'grid', gridTemplateColumns: '220px repeat(3, 1fr)', background: 'rgba(224,184,79,0.14)'}}>
            <div style={{padding: 22, font: '700 30px Inter', color: '#cfd3e6'}}>Cliente</div>
            {cols.map(([t0, s], i) => <div key={i} style={{padding: '22px 14px', font: '700 30px/1.15 Inter', color: OURO, opacity: ent(t, t0), filter: `blur(${(1 - ent(t, t0)) * 8}px)`}}>{s}</div>)}
          </div>
          {[1, 2, 3, 4, 5].map((n) => (
            <div key={n} style={{display: 'grid', gridTemplateColumns: '220px repeat(3, 1fr)', borderTop: '1px solid rgba(255,255,255,0.1)'}}>
              <div style={{padding: '24px 22px', font: '600 32px Inter', color: '#fff'}}>Cliente {n}</div>
              {cols.map(([t0], i) => <div key={i} style={{padding: '24px 14px', opacity: ent(t, t0 + 0.15 + n * 0.06)}}><div style={{height: 14, width: `${50 + ((n * 37 + i * 23) % 40)}%`, borderRadius: 7, background: 'rgba(255,255,255,0.22)', marginTop: 10}} /></div>)}
            </div>))}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
const LegRosto: React.FC<{b: Bloco; t: number; top?: number}> = ({b, t, top}) => {
  const x = atual(b.txt, t);
  if (!x) return null;
  return (
    <div key={x.t} style={{position: 'absolute', left: 60, right: 60, top: top ?? 1170, textAlign: 'center', textShadow: '0 4px 24px rgba(0,0,0,0.75), 0 0 3px rgba(0,0,0,0.6)'}}>
      {x.peq && <Pal s={x.peq} t0={x.t} t={t} style={{font: '600 44px/1.2 Montserrat', color: '#fff'}} />}
      {x.gde && <Pal s={x.gde} t0={x.gdeT ?? x.t + 0.3} t={t} style={{font: 'italic 600 108px/1.05 Lora', color: '#fff', marginTop: 2}} />}
    </div>
  );
};
export const Talis: React.FC<TalisProps> = (p) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const b = p.blocos.find((x) => t >= x.de && t < x.ate) || p.blocos[p.blocos.length - 1];
  const i = p.blocos.indexOf(b);
  const prev = p.blocos[i - 1];
  const fx = prev ? ent(t, b.de, 0.2) : 1;
  const rosto = (x: Bloco, op: number) => (
    <AbsoluteFill style={{opacity: op}}>
      <AbsoluteFill style={{transform: `scale(${x.zoom ? 1.08 : 1})`, transformOrigin: '50% 42%', filter: `${x.pb ? 'grayscale(1) contrast(1.08)' : 'saturate(1.04) sepia(0.05)'}`}}>
        <OffthreadVideo src={staticFile(p.video)} muted />
      </AbsoluteFill>
      <LegRosto b={x} t={t} top={p.legTop} />
    </AbsoluteFill>
  );
  const view = (x: Bloco, op: number) => x.tipo === 'rosto' ? rosto(x, op)
    : <AbsoluteFill style={{opacity: op, filter: `blur(${(1 - op) * 10}px)`}}>{x.tipo === 'tabela' ? <Tabela b={x} t={t} /> : <Card b={x} t={t} />}</AbsoluteFill>;
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <style>{`@font-face{font-family:Inter;font-weight:600;src:url(${staticFile('fonts/inter-latin-700-normal.woff2')})}@font-face{font-family:Inter;font-weight:700;src:url(${staticFile('fonts/inter-latin-700-normal.woff2')})}` + [600, 800].map((w) => `@font-face{font-family:Montserrat;font-weight:${w};src:url(${staticFile(`fonts/montserrat-latin-${w}-normal.woff2`)})}`).join('') + `@font-face{font-family:Lora;font-weight:600;font-style:italic;src:url(${staticFile('fonts/lora-latin-600-italic.woff2')})}`}</style>
      {/* o áudio vem sempre do vídeo, que fica montado por baixo */}
      <Audio src={staticFile(p.video)} />
      {prev && fx < 1 && view(prev, 1)}
      {view(b, fx)}
    </AbsoluteFill>
  );
};
