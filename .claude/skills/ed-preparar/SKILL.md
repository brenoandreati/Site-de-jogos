---
name: ed-preparar
description: "Abre um vídeo novo para edição: cria _CLAUDE, lê fps e formato, confirma perfil (Scale ou JP) e estilo, transcreve com o whisper do AV Editor e acha as notas faladas ('Nota pro Breno'). Use em /ed-preparar, ao começar um vídeo."
---

# ed-preparar

Deixa o vídeo pronto para cortar. Não corta nem anima nada.

- **Lê:** a pasta do projeto (`Brutos\`, `Docs\`), o roteiro se houver.
- **Escreve:** `_CLAUDE\estado.md`, `_CLAUDE\transcricao.json`, `_CLAUDE\transcricao.txt` (legível, com tempos).
- **Próximo passo:** `/ed-cortes`

## Passo a passo
1. **Pasta:** confira `D:\Videos\AAAA-MM-DD_Nome\` com `Brutos\`. Crie `Docs\`, `Renders\`, `_CLAUDE\` e `_CLAUDE\tmp\` se faltarem. Nunca mexa em `Brutos\`.
2. **Entrada:** um arquivo em `Brutos\` = **decupado** (exportado do CapCut, takes já em ordem; é o normal). Vários = **bruto**. Na dúvida, pergunte.
3. **Ficha técnica (ffprobe):** fps real (de `r_frame_rate`, nunca suposto), resolução, rotação, duração, codec. 9:16 ou 16:9 sai daí; horizontal virando vertical → anote "reenquadrar" para a câmera.
4. **Perfil e estilo:** pergunte, numa mensagem só, o que faltar: perfil (Scale ou JP; quem fala: JP, Flávio ou Breno) e estilo (da `estilos/INDICE.md`; sem estilo dito = padrão JP). Perfil não dito → não segue.
5. **Transcrição:** whisper.cpp do AV Editor (`D:\Projetos\av-editor`, função `transcribe` de `src/pipeline/transcribe.js`; áudio extraído com `extractAudio` de `src/pipeline/ffmpeg.js`). Tempo por palavra (DTW + silencedetect). Salve o JSON e um `.txt` com `[m:ss.ss] frase`.
6. **Take engolido:** procure trechos com som e sem palavra (> 0,8 s, volume acima do silêncio). Retranscreva só esse trecho; se continuar sem texto, anote em Pendências para o Breno ouvir.
7. **Notas faladas:** procure "nota pro Breno" … "fim da nota" (e variações: "nota pra edição", "Breno, aqui..."). Para cada uma: tempo de início e fim, o que pede e qual etapa executa. O trecho da nota sai no corte.
8. **Grafia:** confira nomes próprios e termos contra o roteiro/`Docs\` e o perfil. Corrija só a grafia, nunca a fala.
9. Escreva o `estado.md` (modelo na seção 3 das regras comuns) com `preparar=concluido`.

**Primeira vez no PC:** se ainda não houver `D:\Ferramentas\edicao\scripts\transcrever.mjs`, escreva um script pequeno que chame o `transcribe` do AV Editor e grave os dois arquivos, teste num trecho curto e anote o uso aqui.

## Resumo no chat
Curto: fps, formato, duração, perfil e estilo, quantas palavras, notas faladas achadas (tempo + pedido), trechos sem texto. Próximo: `/ed-cortes`.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão. Nunca inventar a fala: trecho que o whisper não entendeu fica marcado, não adivinhado.
