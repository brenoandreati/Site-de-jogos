import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
const FPS = 30;
const NAVY = '#16294A', OFF = '#F4F1EA';
const DOURADO = '#E0B84F';
let OURO = DOURADO;
let MINUSC = false;
let BARRA = DOURADO;
// regras-de-qualidade.md: entrada ease-out (rápida, freia), blur só durante o movimento
const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
const ent = (t: number, a: number, d = 0.3) => interpolate(t, [a, a + d], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: easeOut});

type Linha = {t: number; s: string; k: 'peq' | 'enf' | 'fim' | 'gde'};
export type Bloco = {de: number; ate: number; tipo: 'edit' | 'pilula' | 'tela' | 'grande'; linhas: Linha[]; icone?: string};
export type JPProps = {
  dur: number; video: string; words: [number, number, string][];
  planos: [number, number][]; // [início, zoom]
  origem: string; faixa?: [number, number]; // área do vídeo 16:9 dentro do 9:16 (y0, y1)
  blocos: Bloco[]; seguir?: number; seguirY?: number; destaque?: string; escala?: number; faixaCor?: string; zoomBase?: number; minusc?: boolean; lateral?: boolean; largura?: number; legY: number; editY: number; dividida?: {corteY: number; titulo?: [string, string]}; natural?: boolean; previa?: boolean; fotos?: [number, number, string, string][]; sfx?: [number, string, number][];
};

const Palavra: React.FC<{s: string; t0: number; t: number; style: React.CSSProperties; barra?: boolean}> = ({s, t0, t, style, barra}) => {
  const a = ent(t, t0, 0.32);
  const b = barra ? interpolate(t, [t0 - 0.16, t0 - 0.08, t0, t0 + 0.06], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  return (
    <span style={{position: 'relative', display: 'inline-block', marginRight: '0.26em', font: style.font}}>
      {b > 0 && <span style={{position: 'absolute', inset: '8% -2%', background: BARRA, transformOrigin: 'left', transform: `scaleX(${b})`}} />}
      <span style={{...style, display: 'inline-block', opacity: a, filter: `blur(${(1 - a) * 10}px)`, transform: `translateY(${(1 - a) * 22}px)`}}>{s}</span>
    </span>
  );
};
const Frase: React.FC<{s: string; t0: number; t: number; style: React.CSSProperties; barra?: boolean; passo?: number}> = ({s, t0, t, style, barra, passo = 0.09}) => (
  <div>{s.split(' ').map((w, i) => <Palavra key={i} s={w} t0={t0 + i * passo} t={t} style={style} barra={barra} />)}</div>
);
const est = (): Record<Linha['k'], React.CSSProperties> => ({
  peq: {font: MINUSC ? '500 50px/1.35 Montserrat' : '500 46px/1.25 Montserrat', color: '#fff'},
  enf: {font: MINUSC ? 'italic 600 92px/1.2 Lora' : 'italic 600 92px/1.08 Lora', color: '#fff'},
  fim: {font: MINUSC ? '800 120px/1.1 Montserrat' : '800 96px/1.05 Montserrat', color: OURO, textTransform: MINUSC ? 'none' : 'uppercase', letterSpacing: MINUSC ? '-0.02em' : undefined},
  gde: {font: '900 112px/1.0 Montserrat', color: OURO, textTransform: 'uppercase'},
});
const sombra = '0 4px 26px rgba(0,0,0,0.7), 0 0 3px rgba(0,0,0,0.5)';

const BlocoView: React.FC<{b: Bloco; t: number; editY: number; legY: number; escala?: number; largura?: number; gabe?: boolean}> = ({b, t, editY, legY, escala = 1, largura = 880, gabe}) => {
  const EST = est();
  const sai = interpolate(t, [b.ate - 0.25, b.ate], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic)});
  const vis = b.linhas.filter((l) => t >= l.t - 0.2);
  const ultimo = (k: Linha['k']) => vis.filter((l) => l.k === k);
  if (b.tipo === 'tela') {
    const k = ent(t, b.de, 0.35);
    return (
      <AbsoluteFill style={{background: NAVY, opacity: Math.min(k, sai), justifyContent: 'center', padding: '0 90px', filter: `blur(${(1 - Math.min(k, sai)) * 12}px)`}}>
        <AbsoluteFill style={{background: 'repeating-linear-gradient(135deg, rgba(255,255,255,0.04) 0 2px, transparent 2px 46px)'}} />
        <div style={{position: 'relative', textAlign: 'left'}}>
          {gabe ? vis.map((l, i) => l.k === 'peq'
            // bloco tipográfico (gabe-linha-editorial): frase em peso fino, número gigante em caixa dourada
            ? <Frase key={i} s={l.s} t0={l.t} t={t} style={{font: '500 64px/1.3 Montserrat', color: '#fff'}} />
            : <div key={i} style={{marginTop: 26, display: 'inline-block', padding: '6px 34px 14px', background: DOURADO, transformOrigin: 'left', transform: `scaleX(${ent(t, l.t - 0.1, 0.3)})`}}><Frase s={l.s} t0={l.t} t={t} style={{font: '900 190px/1 Montserrat', color: NAVY, letterSpacing: '-0.03em'}} /></div>)
          : vis.map((l, i) => <Frase key={i} s={l.s} t0={l.t} t={t} style={{...EST[l.k], ...(l.k === 'peq' ? {font: '600 56px/1.25 Montserrat', textTransform: 'uppercase'} : {}), ...(l.k === 'gde' ? {fontSize: 150} : {})}} barra={l.k !== 'peq'} />)}
        </div>
      </AbsoluteFill>
    );
  }
  if (b.tipo === 'pilula') {
    const k = ent(t, b.de, 0.4);
    const txt = vis.map((l) => l.s).join(' ');
    return (
      <div style={{position: 'absolute', left: 70, right: 70, top: legY - 40, display: 'flex', justifyContent: 'center', opacity: Math.min(k, sai), transform: `translateY(${(1 - k) * 40}px) scale(${0.94 + 0.06 * k})`, transformOrigin: '50% 100%', filter: `blur(${(1 - k) * 8}px)`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 26, padding: '26px 38px', borderRadius: 44, background: 'rgba(22,41,74,0.55)', backdropFilter: 'blur(22px)', border: '1.5px solid rgba(255,255,255,0.22)', boxShadow: '0 20px 60px rgba(0,0,0,0.35)', maxWidth: 900}}>
          <div style={{width: 76, height: 76, flex: 'none', borderRadius: 20, background: OURO, display: 'flex', alignItems: 'center', justifyContent: 'center', font: '900 44px Montserrat', color: NAVY}}>!</div>
          <div style={{font: '600 44px/1.25 Montserrat', color: '#fff'}}>
            {vis.map((l, i) => <Frase key={i} s={l.s} t0={l.t} t={t} style={{font: 'inherit', color: l.k === 'fim' ? OURO : '#fff', fontWeight: l.k === 'fim' ? 800 : 600}} />)}
          </div>
        </div>
        {txt ? null : null}
      </div>
    );
  }
  if (b.tipo === 'grande') {
    return (
      <div style={{position: 'absolute', left: 70, right: 70, top: legY - 120, textAlign: 'center', opacity: sai, textShadow: sombra}}>
        {ultimo('peq').slice(-1).map((l) => <Frase key={l.t} s={l.s} t0={l.t} t={t} style={{font: '600 50px/1.2 Montserrat', color: '#fff'}} />)}
        {ultimo('gde').slice(-1).map((l) => <Frase key={l.t} s={l.s} t0={l.t} t={t} style={EST.gde} />)}
      </div>
    );
  }
  // edit: bloco editorial à esquerda (horizontal-reflexao-1)
  return (
    <div style={{position: 'absolute', left: 80, width: largura / escala, top: editY, transform: `scale(${escala})`, transformOrigin: 'left top', opacity: sai, filter: `blur(${(1 - sai) * 14}px)`, textShadow: sombra}}>
      {vis.map((l, i) => <Frase key={i} s={l.s} t0={l.t} t={t} style={EST[l.k]} barra={l.k !== 'peq'} />)}
    </div>
  );
};

const Legenda: React.FC<{p: JPProps; t: number}> = ({p, t}) => {
  if ((!p.dividida && p.blocos.some((b) => t >= b.de && t < b.ate)) || (p.seguir !== undefined && t >= p.seguir)) return null;
  // grupos de até 5 palavras, quebrando em pontuação ou pausa
  const g: [number, number, string][][] = [];
  let cur: [number, number, string][] = [];
  const palavrao = /^(porra|caralho|cagada|merda|puta)/i;
  p.words.forEach((w, i) => {
    if (palavrao.test(w[2])) return;
    cur.push(w);
    const nx = p.words[i + 1];
    if (cur.length >= 5 || /[.,?!]$/.test(w[2]) || !nx || nx[0] - w[1] > 0.3) { g.push(cur); cur = []; }
  });
  const grp = g.find((x, i) => t >= x[0][0] - 0.05 && t < (g[i + 1] ? g[i + 1][0][0] - 0.05 : x[x.length - 1][1] + 0.4));
  if (!grp) return null;
  if (p.lateral) {
    // legenda na lateral (referência do carro): frase pequena + última palavra grande
    const e = p.escala || 1, EST = est();
    // palavra grande = a mais longa da frase (a que carrega o sentido), na ordem de leitura
    const lim = (w: string) => w.replace(/[^\p{L}\p{N}]/gu, '').length;
    const k = grp.reduce((m, w, i) => (lim(w[2]) > lim(grp[m][2]) ? i : m), 0);
    return (
      <div style={{position: 'absolute', left: 80, width: (p.largura || 880) / e, top: p.editY, transform: `scale(${e})`, transformOrigin: 'left top', textShadow: sombra}}>
        {[grp.slice(0, k), grp.slice(k, k + 1), grp.slice(k + 1)].map((parte, j) => parte.length > 0 && (
          <div key={j}>{parte.map((w) => t >= w[0] - 0.05 && <Palavra key={w[0]} s={w[2].toLowerCase().replace(/[.,!?]$/, '')} t0={w[0] - 0.05} t={t} style={j === 1 ? EST.fim : EST.peq} />)}</div>))}
      </div>
    );
  }
  return (
    <div style={{position: 'absolute', left: 80, right: 80, top: p.legY, textAlign: 'center', textShadow: sombra}}>
      {grp.map((w, i) => p.previa && t < w[0] - 0.05 ? <span key={i} style={{display: 'inline-block', marginRight: '0.26em', font: '600 50px/1.25 Montserrat', color: 'rgba(255,255,255,0.35)'}}>{(p.natural ? w[2] : w[2].toLowerCase()).replace(/[.,!?]$/, '')}</span> : t >= w[0] - 0.05 && <Palavra key={i} s={(p.natural ? w[2] : w[2].toLowerCase()).replace(/[.,!?]$/, '')} t0={w[0] - 0.05} t={t} style={{font: '600 50px/1.25 Montserrat', color: '#fff'}} />)}
    </div>
  );
};

const Seguir: React.FC<{t0: number; t: number; y: number}> = ({t0, t, y}) => {
  const k = ent(t, t0, 0.45);
  const clique = t >= t0 + 0.9;
  const cx = interpolate(t, [t0 + 0.2, t0 + 0.85], [380, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: easeOut});
  const press = interpolate(t, [t0 + 0.85, t0 + 0.92, t0 + 1.05], [1, 0.94, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: y, display: 'flex', justifyContent: 'center', opacity: k, transform: `translateY(${(1 - k) * 50}px)`, filter: `blur(${(1 - k) * 8}px)`}}>
      <div style={{position: 'relative', transform: `scale(${press})`, display: 'flex', alignItems: 'center', gap: 22, padding: '22px 44px 22px 24px', borderRadius: 60, background: NAVY, border: `3px solid ${clique ? OURO : 'rgba(255,255,255,0.25)'}`, boxShadow: '0 20px 60px rgba(0,0,0,0.4)'}}>
        <div style={{width: 72, height: 72, borderRadius: 36, background: OURO, color: NAVY, font: '900 34px Montserrat', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>JP</div>
        <div style={{font: '600 40px Montserrat', color: '#fff'}}>@jp.andradesilva</div>
        <div style={{marginLeft: 10, padding: '12px 30px', borderRadius: 30, background: clique ? 'transparent' : OURO, border: `2px solid ${OURO}`, font: '800 36px Montserrat', color: clique ? OURO : NAVY}}>{clique ? 'Seguindo' : 'Seguir'}</div>
        <svg width={64} height={64} viewBox="0 0 24 24" style={{position: 'absolute', right: 20 - cx, bottom: -40, transform: `scale(${press})`}}><path d="M5 3l14 8-6 1.5L10 19z" fill="#fff" stroke={NAVY} strokeWidth={1.2} strokeLinejoin="round" /></svg>
      </div>
    </div>
  );
};

export const JP: React.FC<JPProps> = (p) => {
  const t = useCurrentFrame() / FPS;
  OURO = p.destaque || DOURADO;
  MINUSC = !!p.minusc;
  BARRA = p.dividida ? DOURADO : OURO;
  let z = 1;
  for (const [a, zz] of p.planos) if (t >= a) z = zz;
  const fontes = [500, 600, 800, 900].map((w) => `@font-face{font-family:Montserrat;font-weight:${w};src:url(${staticFile(`fonts/montserrat-latin-${w === 500 ? 600 : w}-normal.woff2`)})}`).join('') + `@font-face{font-family:Lora;font-weight:600;font-style:italic;src:url(${staticFile('fonts/lora-latin-600-italic.woff2')})}`;
  const fx = p.faixa;
  return (
    <AbsoluteFill style={{background: p.faixaCor || NAVY}}>
      <style>{fontes}</style>
      {p.dividida ? <>
        {/* tela dividida (gabe-tela-dividida-1): painel em cima, JP embaixo com o corpo cortado */}
        <div style={{position: 'absolute', left: 0, right: 0, top: 960, bottom: 0, overflow: 'hidden'}}>
          <div style={{position: 'absolute', left: 0, width: 1080, height: 1920, top: -p.dividida.corteY, filter: 'saturate(1.04) sepia(0.04) contrast(1.03)'}}><OffthreadVideo src={staticFile(p.video)} /></div>
          <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 260, background: 'linear-gradient(180deg, rgba(22,41,74,0.85), rgba(22,41,74,0))'}} />
        </div>
        <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 960, background: NAVY, overflow: 'hidden'}}>
          <AbsoluteFill style={{background: 'repeating-linear-gradient(135deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 46px)'}} />
          {p.dividida.titulo && !p.blocos.some((b) => t >= b.de - 0.3 && t < b.ate + 0.3) && (p.seguir === undefined || t < p.seguir) && (
            <div style={{position: 'absolute', left: 90, right: 90, top: 330, opacity: interpolate(Math.min(...p.blocos.map((b) => Math.min(Math.abs(t - b.de), Math.abs(t - b.ate))), 9), [0.3, 0.6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>
              <div style={{display: 'flex', alignItems: 'center', gap: 18, font: '600 38px Montserrat', color: DOURADO, letterSpacing: '0.08em', textTransform: 'uppercase'}}><div style={{width: 56, height: 4, background: DOURADO}} />{p.dividida.titulo[0]}</div>
              <div style={{marginTop: 24, font: '800 104px/1.05 Montserrat', color: '#fff', letterSpacing: '-0.02em'}}>{p.dividida.titulo[1]}</div>
            </div>)}
        </div>
        <div style={{position: 'absolute', left: 0, right: 0, top: 958, height: 4, background: DOURADO, opacity: 0.8}} />
      </> : <AbsoluteFill style={{transform: `scale(${z * (p.zoomBase || 1)})`, transformOrigin: p.origem, filter: 'saturate(1.04) sepia(0.04) contrast(1.03)'}}>
        <OffthreadVideo src={staticFile(p.video)} />
      </AbsoluteFill>}
      {!fx && !p.dividida && <div style={{position: 'absolute', left: 0, right: 0, top: 980, bottom: 0, background: 'linear-gradient(180deg, rgba(22,41,74,0) 0%, rgba(22,41,74,0.55) 45%, rgba(22,41,74,0.7) 100%)'}} />}
      {!fx && !p.dividida && <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 760, background: 'linear-gradient(0deg, rgba(22,41,74,0) 0%, rgba(22,41,74,0.5) 70%, rgba(22,41,74,0.6) 100%)'}} />}
      {fx && <>
        <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: fx[0], background: p.faixaCor || NAVY}} />
        <div style={{position: 'absolute', left: 0, right: 0, top: fx[1], bottom: 0, background: p.faixaCor || NAVY}} />
      </>}
      {p.blocos.filter((b) => t >= b.de && t < b.ate).map((b) => <BlocoView key={b.de} b={b} t={t} editY={p.editY} legY={p.legY} escala={p.escala} largura={p.largura} gabe={p.previa} />)}
      {(p.fotos || []).filter(([a, d]) => t >= a && t < a + d).map(([a, d, src, cred]) => {
        // foto (b-roll) em janela no alto, sem cobrir o rosto; entra e sai com ease-out
        const k = Math.min(ent(t, a, 0.35), interpolate(t, [a + d - 0.25, a + d], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        return (
          <div key={a} style={{position: 'absolute', left: 110, right: 110, top: 240, opacity: k, transform: `translateY(${(1 - k) * 30}px) scale(${0.96 + 0.04 * k})`, filter: `blur(${(1 - k) * 8}px)`}}>
            <div style={{borderRadius: 36, overflow: 'hidden', border: '3px solid rgba(255,255,255,0.9)', boxShadow: '0 24px 70px rgba(0,0,0,0.45)'}}>
              <Img src={staticFile(src)} style={{display: 'block', width: '100%', height: 520, objectFit: 'cover'}} />
            </div>
            <div style={{marginTop: 10, font: '500 22px Montserrat', color: 'rgba(255,255,255,0.85)', textAlign: 'right', textShadow: sombra}}>{cred}</div>
          </div>);
      })}
      <Legenda p={p} t={t} />
      {p.seguir !== undefined && t >= p.seguir && <Seguir t0={p.seguir} t={t} y={p.seguirY ?? p.legY - 200} />}
      {(p.sfx || []).map(([at, f, v], i) => <Sequence key={i} from={Math.max(0, Math.round(at * FPS))}><Audio src={staticFile(`sfx/${f}.wav`)} volume={v} /></Sequence>)}
    </AbsoluteFill>
  );
};
