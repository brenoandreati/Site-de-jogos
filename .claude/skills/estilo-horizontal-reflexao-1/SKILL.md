---
name: estilo-horizontal-reflexao-1
description: Aplica o estilo de edição "horizontal-reflexao-1" (vídeo horizontal de um take, legenda pequena palavra a palavra e bloco editorial à esquerda com sans fina, serifa itálica e sans grossa nas frases-chave, jump cut por frase, botão Seguir clicado no CTA) num vídeo decupado do JP ou da Scale. Use para todo vídeo gravado na horizontal (carro, reflexão, fala longa) ou quando pedirem "estilo horizontal", "estilo do carro", "horizontal-reflexao-1".
---

# Estilo horizontal-reflexao-1

Assinatura:
- Dois modos de texto: legenda pequena central palavra a palavra + bloco editorial à esquerda só nas frases-chave.
- Bloco com 3 pesos (Montserrat fina, Lora itálica, Montserrat grossa em dourado), montado palavra a palavra com uma barra antes de cada palavra.
- Jump cut no começo de cada frase, alternando enquadramento 100% e 115%.
- Espaço vazio à esquerda do quadro reservado para o bloco.
- CTA com botão "Seguir" clicado pelo cursor.

**A referência manda no ritmo e na estrutura. A Scale manda na cor, no tom, no texto e no final.**
Perfil de destino (Scale ou JP) não informado → pergunte antes de editar. Melhor para o JP.

## Antes de editar, leia
0. `clientes/scale-jp/agente-edicao.md` (fonte oficial; regras inegociáveis)
1. `estilos/horizontal-reflexao-1/estilo.md` (o estilo cru, com frames-chave)
2. `estilos/horizontal-reflexao-1/aplicacao-jp.md` ou `aplicacao-scale.md` (a receita: é ela que manda)
3. `clientes/<cliente>/perfil-edicao.md` e `estilos/sfx-texto/catalogo.md`

## Passo a passo com a decupagem
1. Transcreva com tempo por palavra (faster-whisper, modelo medium, `language='pt'`). Corte a fala emendada (respiro ≤ 0,15 s, só no silêncio). Duração 21 a 60 s.
2. Corte seco no começo de cada frase; planos pares com crop de 115% no rosto.
3. Escolha as frases-chave que viram **bloco** (tese do gancho, lista, pergunta, conclusão em contraste, fecho), no máximo 1 a cada ~6 s. Em cada bloco, marque: linha pequena, palavra em itálico e palavra final grossa em dourado. Mostre essa lista ao Breno junto do plano.
4. O resto da fala vai na legenda pequena central (minúsculas, palavra a palavra, até 6 palavras).
5. Gancho: a tese no primeiro bloco, nos 3 primeiros segundos.
6. Som: fala limpa, sem trilha por baixo; no máximo 3 SFX do catálogo (clique duplo no botão Seguir; whoosh curto na palavra final da tese e da conclusão).
7. Cor: natural e quente, pele real, exterior sem estourar.
8. CTA: botão azul-marinho "Seguir @<perfil>" clicado pelo cursor → "Seguindo" com borda dourada, no CTA único do perfil.
9. Formato: 16:9 1920x1080 por padrão [CONFIRMAR]; se for 9:16, bloco no terço de cima e legenda a 72%.

## Entrega
Tudo na ordem da skill `editar-video` + render se houver os arquivos.
Confira também: bloco só nas frases-chave? palavra final em dourado e no máximo 2 cores no quadro? nada de texto em cima do rosto? palavrão fora da tela?
