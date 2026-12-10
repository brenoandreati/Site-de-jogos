# Sons de efeito para texto (pack de Gabe Beraldo, @gabeberaldo)

15 sons feitos para animações de texto. Cada um tem um **pico** (o momento mais forte do som). **Alinhe o pico com o quadro em que o texto entra.**

**Onde estão os arquivos:** no Google Drive do Breno, `pack-soundfx-texto-gabe-beraldo.zip`
(https://drive.google.com/file/d/1VmQu661g0AtMP0mf89f8CwIi-MIULaZG/view).
Os .wav **não** vão para este repositório, porque ele é público e o pack não autoriza redistribuir.
Para usar num chat: baixe o zip do Drive (conector Google Drive) para o scratchpad e descompacte numa pasta nova.

## Regra da marca (manda sobre o pack)
- SFX só com função, como diz `clientes/scale-jp/agente-edicao.md`: o som explica o que aparece (um número subindo, um clique, um texto digitado).
- **No máximo 2 ou 3 SFX por vídeo.** Nunca um som a cada corte nem a cada palavra no vídeo inteiro.
- **Volume:** de -18 a -24 dB abaixo da fala, sem cobrir nenhuma palavra.
- **Sem música por cima da fala.** O SFX pode tocar, mas curto e baixo.

## O catálogo

| Arquivo | Animação de texto | Pico | Duração | Scale/JP |
|---|---|---|---|---|
| parte 2/07 contador subindo | número sobe até o valor final | 0,95 s (número chega no fim) | 1,57 s | **Usar.** Contador do gancho (`estilo-talis-1`). Só com número real |
| parte 2/04 pulo com quique | palavra pousa | 0,03 s | 0,18 s | **Usar.** Clique da pílula do CTA (`estilo-alfredo-1`) ou do print com clique |
| parte 2/05 digitando | texto digitado letra a letra | 1,685 s | 2,05 s | **Usar.** Print de IA / prompt sendo digitado (Scale, IA NA PRÁTICA) |
| parte 2/02 palavras deslizando | palavra entra deslizando | 0,115 s | 0,35 s | **Usar.** Entrada da palavra grande dourada ou da tela azul-marinho cheia |
| parte 1/03 surge do desfoque | texto sai do desfoque | 0,15 s | 0,47 s | **Usar.** Transição por desfoque de 0,2 s (`estilo-alfredo-1`) |
| parte 2/03 desfoque suave | texto aparece do desfoque | 0,405 s | 0,91 s | **Usar.** Frase-virada ou cartela final, uma vez |
| parte 1/02 desliza pra esquerda | palavras saem pela esquerda | 0,215 s | 0,51 s | Com cuidado: lista curta (até 3 itens) |
| parte 2/08 palavras trocando | uma palavra troca pela outra | 1,345 s | 2,51 s | Com cuidado: bloco "não é X, não é Y" (`estilo-talis-1`) |
| parte 2/01 palavras subindo | uma palavra sobe por vez | 0,195 s | 0,91 s | Com cuidado: só no gancho, nunca na legenda inteira |
| parte 1/01 cada palavra sobe | palavras sobem com bipe | 0,53 s | 0,66 s | Com cuidado: bipe eletrônico, melhor só na Scale |
| parte 1/05 desfoque por palavra | uma palavra por vez sai do desfoque | 0,75 s | 1,11 s | Com cuidado: pings agudos, volume bem baixo |
| parte 1/04 letras quicando | letras quicam | 0,045 s | 0,43 s | **Não entra.** Boing é cômico e infantil, fora do tom da marca |
| parte 1/06 letras piscando | letras piscam | 0,315 s | 0,48 s | **Não entra.** Piscar e faísca parecem efeito de falha (glitch) |
| parte 1/07 desfoque aleatório | letras aparecem aleatórias | 0,08 s | 0,74 s | **Não entra.** O brilho cintilante puxa para o neon |
| parte 2/06 pisca-pisca | texto acende com cliques | 0,27 s | 0,82 s | **Não entra.** Pisca-pisca é falha (glitch), que a marca proíbe |

Quando o som é "1 por palavra" (bipes, cliques, woosh, pings), toque um som por palavra que entra. Use só em blocos de até 3 ou 4 palavras.

## Como posicionar (ffmpeg)
Para o pico cair no tempo T do vídeo final, o som começa em `T - pico`:
```bash
ffmpeg -i video.mp4 -i "parte 2/07 contador subindo - carga + cliques.wav" \
  -filter_complex "[1:a]adelay=<(T-0.95)*1000>|<(T-0.95)*1000>,volume=-20dB[s];[0:a][s]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4
```
No plano de edição, escreva na coluna "o que se ouve": `SFX parte 2/07 (pico em 0:02.40)`.
