import React from 'react';
import {AbsoluteFill, Audio, Sequence, OffthreadVideo, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
const FPS = 30;
const NAVY = '#03081B', AZUL = '#1B43F3', OURO = '#E0B84F';
type Ch = [number, string];
export type Camada = {de: number; ate: number; tipo: 'pilula' | 'cheia' | 'grande'; icone?: string; titulo?: string; texto?: Ch[]; peq?: Ch; gde?: Ch; peq2?: Ch; ouro?: boolean};
export type AlfProps = {dur: number; video: string; camadas: Camada[]; zooms: [number, number][]; cliques?: number[]; topPil?: number; topGde?: number};
const ease = Easing.bezier(0.22, 1, 0.36, 1);
const ent = (t: number, a: number, d = 0.22) => interpolate(t, [a, a + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
const Icone: React.FC<{n?: string}> = ({n}) => {
  const p: Record<string, string> = {
    globo: 'M12 3a9 9 0 100 18 9 9 0 000-18zM3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18',
    pin: 'M12 21s-7-6.2-7-11.5A7 7 0 0119 9.5C19 14.8 12 21 12 21zM12 12a2.5 2.5 0 100-5 2.5 2.5 0 000 5z',
    queda: 'M3 6l6 6 4-4 8 8M15 16h6v-6',
    lista: 'M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01',
    escudo: 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6l8-3zM8.5 12l2.5 2.5 4.5-5',
    link: 'M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1',
    balanca: 'M12 3v18M7 21h10M5 7h14M5 7l-3 7a3 3 0 006 0zM19 7l-3 7a3 3 0 006 0z',
    moeda: 'M12 3a9 9 0 100 18 9 9 0 000-18zM15 9c0-1.1-1.3-2-3-2s-3 .9-3 2 1.3 2 3 2 3 .9 3 2-1.3 2-3 2-3-.9-3-2M12 5.5v13',
    pessoa: 'M12 12a4 4 0 100-8 4 4 0 000 8zM4 21c0-4 3.6-6 8-6s8 2 8 6',
    caixa: 'M3 8l9-5 9 5v8l-9 5-9-5zM3 8l9 5 9-5M12 13v8',
    alerta: 'M12 3l10 18H2zM12 10v5M12 18h.01',
  };
  return (
    <div style={{width: 76, height: 76, borderRadius: 38, background: AZUL, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>
      <svg width={42} height={42} viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth={1.9} strokeLinecap="round" strokeLinejoin="round"><path d={p[n || 'globo']} /></svg>
    </div>
  );
};
const Palavras: React.FC<{ch: Ch; t: number; style?: React.CSSProperties}> = ({ch, t, style}) => {
  const ws = ch[1].split(' ');
  return <span style={style}>{ws.map((w, i) => { const a = ent(t, ch[0] + i * 0.09, 0.2); return <span key={i} style={{display: 'inline-block', opacity: a, filter: `blur(${(1 - a) * 8}px)`, transform: `translateY(${(1 - a) * 10}px)`, marginRight: '0.26em'}}>{w}</span>; })}</span>;
};
const Grande: React.FC<{c: Camada; t: number; cheia?: boolean; top?: number}> = ({c, t, cheia, top}) => (
  <div style={{position: 'absolute', left: 50, right: 50, top: cheia ? 700 : (top ?? 1010), textAlign: 'center', textShadow: cheia ? 'none' : '0 4px 24px rgba(0,0,0,0.6), 0 0 3px rgba(0,0,0,0.5)'}}>
    {c.peq && <div style={{font: '500 46px/1.2 Inter', color: '#fff'}}><Palavras ch={c.peq} t={t} /></div>}
    {c.gde && <div style={{font: `900 ${cheia ? 170 : 128}px/1.02 Montserrat`, color: c.ouro === false ? '#fff' : OURO, letterSpacing: -3, marginTop: 6}}><Palavras ch={c.gde} t={t} /></div>}
    {c.peq2 && <div style={{font: '500 44px/1.2 Inter', color: cheia ? 'rgba(255,255,255,0.85)' : '#fff', marginTop: 10}}><Palavras ch={c.peq2} t={t} /></div>}
  </div>
);
const Pilula: React.FC<{c: Camada; t: number; top?: number}> = ({c, t, top}) => (
  <div style={{position: 'absolute', left: 90, right: 90, top: top ?? 1060, minHeight: 150, borderRadius: 40, background: 'rgba(255,255,255,0.74)', backdropFilter: 'blur(30px)', WebkitBackdropFilter: 'blur(30px)', boxShadow: '0 12px 40px rgba(0,0,0,0.25)', display: 'flex', alignItems: 'center', gap: 26, padding: '26px 34px'}}>
    <Icone n={c.icone} />
    <div style={{minWidth: 0}}>
      {c.titulo && <div style={{font: '600 30px/1.2 Inter', color: '#5b6070'}}>{c.titulo}</div>}
      <div style={{font: '700 46px/1.2 Inter', color: NAVY, marginTop: 4}}>{(c.texto || []).map((ch, i) => <Palavras key={i} ch={ch} t={t} />)}</div>
    </div>
  </div>
);
const TelaCheia: React.FC = () => (
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 20%, #1E3BB0 0%, #0B1B66 45%, ${NAVY} 100%)`}}>
    <AbsoluteFill style={{background: 'repeating-linear-gradient(135deg, rgba(255,255,255,0.05) 0 2px, transparent 2px 46px)'}} />
  </AbsoluteFill>
);
export const Alfredo: React.FC<AlfProps> = (p) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const fontes = [[500, 'inter-latin-500-normal'], [600, 'inter-latin-700-normal'], [700, 'inter-latin-700-normal']] as const;
  let z = 1;
  for (const [a, b] of p.zooms) if (t >= a && t < b) z = 1.08;
  // desfoque de transição: 0,2 s em volta de cada troca de zoom e de cada entrada/saída de tela cheia
  const trocas = [...p.zooms.flat(), ...p.camadas.filter((c) => c.tipo === 'cheia').flatMap((c) => [c.de, c.ate])];
  let bl = 0;
  for (const x of trocas) bl = Math.max(bl, 1 - Math.min(1, Math.abs(t - x) / 0.1));
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <style>{fontes.map(([w, n]) => `@font-face{font-family:Inter;font-weight:${w};src:url(${staticFile(`fonts/${n}.woff2`)}) format('woff2');}`).join('') + `@font-face{font-family:Montserrat;font-weight:900;src:url(${staticFile('fonts/montserrat-latin-900-normal.woff2')}) format('woff2');}`}</style>
      <AbsoluteFill style={{transform: `scale(${z})`, transformOrigin: '50% 30%', filter: `blur(${bl * 14}px) saturate(1.05) sepia(0.06) brightness(1.02)`}}>
        <OffthreadVideo src={staticFile(p.video)} />
      </AbsoluteFill>
      {p.camadas.map((c, i) => {
        if (t < c.de - 0.01 || t >= c.ate) return null;
        const a = Math.min(ent(t, c.de, 0.2), 1 - ent(t, c.ate - 0.2, 0.2));
        const st: React.CSSProperties = {opacity: a, filter: `blur(${(1 - a) * 12}px)`};
        if (c.tipo === 'cheia') return <AbsoluteFill key={i} style={st}><TelaCheia /><Grande c={c} t={t} cheia /></AbsoluteFill>;
        if (c.tipo === 'pilula') return <AbsoluteFill key={i} style={{...st, transform: `translateY(${(1 - a) * 24}px)`}}><Pilula c={c} t={t} top={p.topPil} /></AbsoluteFill>;
        return <AbsoluteFill key={i} style={st}><Grande c={c} t={t} top={p.topGde} /></AbsoluteFill>;
      })}
      {(p.cliques || []).map((c, i) => <Sequence key={i} from={Math.round(c * FPS)} durationInFrames={20} layout="none"><Audio src={staticFile('sfx/click.wav')} volume={0.9} /></Sequence>)}
    </AbsoluteFill>
  );
};
