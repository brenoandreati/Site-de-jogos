---
name: ed-camera
description: "Põe o zoom por frase (100/108%) e a ênfase de câmera no vídeo, e reenquadra horizontal para vertical quando precisa. Use em /ed-camera, após a ed-animacao."
---

# ed-camera

Câmera sutil que disfarça o jump cut e marca as frases mais fortes. Nada chama atenção para si.

- **Lê:** estado, `cortes.json`, `animacao.json` (onde há cartão), transcrição.
- **Escreve:** zoom no `animacao.json` (opção `zoomFrases` e marcas de ênfase), `Renders\<nome>_cam_v01.mp4`.
- **Próximo passo:** `/ed-som`

## Ofício
- **Zoom por frase:** alterna 100% e 108% a cada frase, com aproximação lenta (o `zoomPorFrase` do AV Editor já faz isso). A troca cai no corte, nunca no meio da palavra.
- **Ênfase:** 108% na frase mais forte, **no máximo 2 ou 3 por vídeo**. Nunca acima de 108%, nunca shake, nunca zoom rápido.
- **Com cartão entrando:** câmera parada até ele assentar.
- **Sem seguir rosto**, exceto horizontal virando vertical: aí o recorte 9:16 acompanha o rosto, com movimento lento e sem tremer.
- Vídeo 16:9 (carro, reflexão): veja `estilos/horizontal-reflexao-1/`.

## Passo a passo
1. Liste no chat só as ênfases (tempo + frase), em 1 a 3 linhas. O zoom por frase é automático e não precisa de aprovação.
2. Render. Se a câmera for só por trecho ("até 0:40"), faça o trecho.
3. `camera=aguardando_aprovacao`. Correção pelo tempo ("0:12, tira o zoom"), versão nova, aprendizado no caderno. Aprovado: `camera=concluido`.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão.
