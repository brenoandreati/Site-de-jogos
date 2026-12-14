---
name: ed-animacao
description: "Planeja e renderiza as animações do vídeo cortado: gancho, ênfases e cartela de CTA, no padrão JP do AV Editor (Remotion). Lista aprovada no chat antes do render. Use em /ed-animacao, após a ed-cortes."
---

# ed-animacao

Decide o que aparece na tela e quando, aprova em lista curta no chat e renderiza com o Remotion do AV Editor.

- **Lê:** estado, `cortes.json`, transcrição remapeada ao corte, perfil, `estilos/<estilo>/aplicacao-<perfil>.md`, `estilos/biblioteca-animacoes.md`, notas faladas de animação.
- **Escreve:** `_CLAUDE\animacao.json` (a análise do AV Editor: título, rótulo, ênfases, cartões, fotos, ancorados em IDs de palavra), `Renders\<nome>_anim_v01.mp4`.
- **Próximo passo:** `/ed-camera`

Se `cortes` não estiver `concluido`, pare.

## Ofício
- **O conteúdo decide a animação.** Para cada ideia, a forma que explica melhor aquela ideia; o estilo escolhido manda no ritmo, o perfil manda na cor, tom e texto.
- **Densidade:**
  - **gancho** nos 2 a 3 primeiros s: texto de promessa (título com rótulo); contador só com número real dito na fala;
  - **meio:** só ênfase, **uma camada por frase** (palavra grande dourada, pílula ou cartão lista/passos);
  - **fim:** cartela de **CTA único** do perfil. Sem CTA no contexto → `[CONFIRMAR COM O BRENO]`.
- Não entra onde a fala se sustenta sozinha. Uma coisa protagonista por vez.
- Item que nasce de uma palavra entra **na palavra** (tempo da transcrição). Texto segura ~1 a 1,5 s depois da última palavra.
- Notas faladas sobre animação têm prioridade: faça como foi pedido.
- Nunca neon, glitch, shake, zoom agressivo, transição giratória. Nada de número, nome ou dado que não esteja na fala ou no `Docs\`.
- **Prints e fotos:** vêm do Breno (`Docs\`). Liste a pasta antes; faltou, pergunte. Nunca gerar print falso.

## Passo a passo
1. Leia a fala no tempo do vídeo cortado.
2. Monte a lista no chat, curta, uma linha por item: `A01 · 0:00–0:03 · gancho · título "…" rótulo "…"`. Inclua a cartela final.
3. Espere o "ok". Ajustes pelo número ("A03 tira", "A05 vira pílula").
4. Grave `animacao.json` e renderize com o Remotion do AV Editor (`computePlan` + `renderFinal`), legenda junto. **Primeira vez:** só o gancho, o Breno confere, depois o resto.
5. `animacao=aguardando_aprovacao`.

## Revisão e aprovação
Correção pelo tempo ou pelo número, versão nova, aprendizados no caderno. Aprovado: `animacao=concluido`, sugira `/clear` e `/editar`.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão.
