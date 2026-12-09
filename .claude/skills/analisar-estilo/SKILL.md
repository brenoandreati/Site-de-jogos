---
name: analisar-estilo
description: O analista de edição do time. Recebe um vídeo de referência (arquivo ou link de Reel/TikTok/YouTube), destrincha frame a frame, documenta o estilo de edição e já gera a adaptação dele para os perfis Scale e JP, mais uma skill `estilo-<nome>` pronta pra aplicar num vídeo decupado. Use sempre que o usuário mandar um vídeo dizendo "gostei desse estilo", "analisa essa edição", "quero editar assim", "referência de edição".
---

# Analisar estilo de edição

Objetivo: transformar um vídeo de referência em um **estilo reproduzível** e já adaptado à Scale e ao JP.

**Princípio:** a referência manda no ritmo e na estrutura. A Scale manda na cor, no tom, no texto e no final.
Replicar a lógica, nunca o arquivo. Fonte oficial do padrão Scale/JP: `clientes/scale-jp/agente-edicao.md`.

## 1. Destrinchar

```bash
SCR=<scratchpad>/estilos/<nome>
python3 -I ferramentas/destrinchar_video.py "<arquivo-ou-link>" "$SCR" --fps 4
```
- `<nome>`: kebab-case curto que descreva o estilo (ex.: `cortes-secos-legenda-amarela`), ou o @ da referência.
- Vídeo muito rápido (plano médio < 0,6 s)? rode de novo com `--fps 8`.
- Download falhou (Instagram costuma bloquear)? peça o arquivo ao usuário. Não invente análise.

## 2. Olhar de verdade
1. `resumo.txt` e `cortes.json`: ritmo objetivo.
2. **Todas** as folhas de contato (`folhas/`), na ordem. Depois os frames de cada corte (`cortes/`).
3. Nos trechos com mudança sem corte (zoom, legenda, sobreposição), abra os frames individuais em `frames/`.
4. `volume.json`: picos curtos = SFX/batida; vales = silêncio cortado ou respiro. Compare os picos com os tempos de corte (corte no beat?).
5. Transcreva o áudio (Gemini em `generativelanguage.googleapis.com`, chave injetada pelo proxy; mande o `audio.wav` ou o `video.mp4` direto — o Gemini também analisa o vídeo e ajuda a confirmar SFX, música e movimentos de câmera). Use a transcrição pra ver como a legenda quebra as falas.

## 3. Documentar: `estilos/<nome>/estilo.md`
Use `estilos/_modelo/estilo.md`. Cada item com **número e tempo** (ex.: "zoom-in de 100→115% em 0,2 s nos 0:03.25"), nunca "dinâmico", "moderno".
Abra com a **tabela curta do documento oficial (Passo 1)**: estrutura, ritmo, texto na tela, música e SFX, enquadramento, emoção dos 3 primeiros segundos, 3 coisas a manter, 3 coisas a descartar.
Depois as seções: ficha técnica · estrutura (gancho / corpo / virada / CTA com tempos) · cortes e ritmo · enquadramento e zoom · legenda (fonte provável, tamanho, posição, cor, destaque, palavras por bloco, animação) · textos e elementos gráficos · B-roll e sobreposições · transições · som (trilha, BPM aproximado, SFX e onde caem, tratamento de voz) · cor · **assinatura do estilo** (as 3–5 coisas que, se tirar, deixa de ser esse estilo) · como reproduzir (CapCut/Premiere/ffmpeg).
Salve 4–8 frames-chave pequenos (≤ 540 px) em `estilos/<nome>/frames-chave/`.

## 4. Mesclar com os clientes
Leia `clientes/scale-jp/agente-edicao.md` (inteiro), `clientes/scale/perfil-edicao.md` e `clientes/jp/perfil-edicao.md`.
Faça a **tradução elemento a elemento** (Passo 2 do documento oficial): cor → azul-marinho/branco/dourado; fonte → sem serifa grossa; música → épica lenta ou fala limpa; cenário → sofá e madeira, carro, escritório, empresa real; texto → uma ideia por tela; CTA → CTA único do perfil. Elemento que conflita com a marca (neon, glitch, shake, zoom agressivo, transição giratória, trilha de trend, SFX a cada corte, texto gigante) é descartado com 1 linha de por quê, e a **função** que ele cumpria é recriada com recurso da marca (ex.: o impacto do zoom vira corte seco para plano mais fechado gravado; o SFX de ênfase vira palavra em dourado).
Para cada cliente, escreva `estilos/<nome>/aplicacao-<cliente>.md` (modelo em `estilos/_modelo/aplicacao.md`):
- **Mantém** (assinatura do estilo que cabe no perfil)
- **Adapta** (ex.: legenda do estilo + fonte/cor do cliente; ritmo do estilo ajustado ao tom do cliente)
- **Não entra** (o que fere a identidade do perfil) e por quê
- **Receita final** com os parâmetros prontos: cortes/s, zoom, legenda, SFX, trilha, cor, gancho, CTA
- **Que tipo de vídeo do cliente combina** com esse estilo
- Scale pesa para tutorial, caso e dado (JP professor, terceira pessoa); JP pesa para história, disciplina e bastidor (primeira pessoa). Diga qual dos dois o estilo serve melhor, ou se serve só a um.
Dado que falte vira [CONFIRMAR]; nunca invente número, CTA ou fala.

## 5. Criar a skill do estilo
Copie `estilos/_modelo/SKILL-estilo.md` para `.claude/skills/estilo-<nome>/SKILL.md` e preencha. A skill tem que funcionar sozinha num chat novo: aponta para `estilo.md` e as aplicações e diz o passo a passo de pegar uma decupagem e devolver o plano de edição.

## 6. Fechar
- Adicione a linha em `estilos/INDICE.md` (nome, referência, 1 frase do que é, melhor uso pra Scale e pra JP).
- `git add` + commit + push na branch da sessão.
- Responda ao usuário curto: a assinatura do estilo em 3–5 bullets, o que muda pra Scale e pra JP, e o nome da skill pra chamar.
