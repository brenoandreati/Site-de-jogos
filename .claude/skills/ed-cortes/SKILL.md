---
name: ed-cortes
description: "Corta o vídeo: no decupado só acabamento fino (pausas, 'éé', recomeços); no bruto escolhe os takes. Entrega o vídeo cortado com legenda para a revisão 1. Use em /ed-cortes, após a ed-preparar."
---

# ed-cortes

Entrega o vídeo cortado, com a legenda JP queimada, para o Breno assistir (**revisão 1**). Sem animação, zoom ou som.

- **Lê:** `_CLAUDE\estado.md`, `_CLAUDE\transcricao.json`, notas faladas.
- **Escreve:** `_CLAUDE\cortes.json` (trechos mantidos em quadros, com o motivo de cada corte), `Renders\<nome>_cortes_v01.mp4`.
- **Próximo passo:** `/ed-animacao`

Se `preparar` não estiver `concluido`, pare e sugira terminar.

## Ofício
- **Decupado (normal):** respeitar a seleção e a ordem do Breno. Só acabamento:
  - pausa acima de 0,15 s vira 0,15 s, cortando **dentro do silêncio**;
  - "éé", "ãã" e recomeço ("eu... eu fui") só quando claros;
  - **nunca cortar antes do fim da palavra** (respiro depois da última sílaba);
  - na dúvida, não corta e marca na lista.
- **Bruto (raro):** escolher o melhor take de cada frase (fala inteira, sem tropeço, energia), seguindo as notas faladas. Mostrar a escolha no chat **antes** de renderizar.
- Trechos de "Nota pro Breno … Fim da nota" saem sempre.
- Troca de take em corte seco, sem dissolve. Roteiro serve só para reconhecer take e grafia, nunca para reescrever a fala.
- Base pronta no AV Editor: `planCuts` (`src/pipeline/cuts.js`) com `pausaMaxima` 0,15 e `cortarVicios`; `renderCut` (`src/pipeline/ffmpeg.js`) com corte seco.

## Passo a passo
1. Leia o estado e as pendências desta etapa.
2. Monte os trechos mantidos (quadros inteiros, no fps real). Liste os cortes duvidosos.
3. Legenda JP palavra por palavra (Remotion do AV Editor, legenda `jp`), só legenda: sem título, cartão ou zoom.
4. Render em `Renders\<nome>_cortes_v01.mp4`. **Primeira vez de todas:** um trecho de 20 s, o Breno confere, anota aqui, e só então o vídeo inteiro.
5. `cortes=aguardando_aprovacao` no estado.

## Resumo no chat
Duração antes → depois, quantos cortes, a lista curta dos duvidosos com tempo ("0:23 recomeço, cortei"; "0:41 pausa longa, mantive"), notas faladas aplicadas, caminho do arquivo.

## Revisão
O Breno assiste e responde pelo tempo ("0:12 volta a frase", "0:30 corta mais"). Ajuste só o citado, versão nova (`_v02`), anote no caderno o que vale para outros vídeos. Legenda errada também se corrige aqui (grafia), nunca a fala.

## Aprovação
`cortes=concluido`, aprendizados anotados, sugira `/clear` e `/editar`.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão.
