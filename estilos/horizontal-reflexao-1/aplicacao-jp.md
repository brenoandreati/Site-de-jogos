# Estilo horizontal-reflexao-1 → JP (@jp.andradesilva)

**Serve melhor ao JP:** primeira pessoa, carro, reflexão, de dono para dono. É o padrão para todo vídeo do JP gravado na horizontal (carro, reflexão, fala longa de um take).

## Mantém
- Os dois modos de texto: legenda pequena palavra a palavra + bloco editorial à esquerda só nas frases-chave.
- A barra que acende antes de cada palavra do bloco.
- Jump cut no começo de cada frase, alternando enquadramento aberto e fechado.
- Botão "Seguir" clicado pelo cursor no CTA.

## Adapta (tradução elemento a elemento)
| Elemento | Na referência | No JP | Por quê |
|---|---|---|---|
| Cor do texto | tudo branco | branco; **a palavra grossa final de cada bloco em dourado** (#E0B84F) | Dourado é o destaque da marca; no máximo 2 cores no quadro |
| Fonte | sans fina + serifa itálica + sans grossa | Montserrat 400 (linha pequena e legenda), **Lora itálica 600** (ênfase), Montserrat 800 (palavra final) | Mesma escolha já aprovada pelo Breno no `talis-1` |
| Barra | branca | branca (ou dourada) [CONFIRMAR] | Função: anunciar a palavra |
| Botão Seguir | azul do Instagram | botão azul-marinho com "Seguir @jp.andradesilva" em branco → vira "Seguindo" com borda dourada | Sem azul saturado; continua lendo como botão |
| Música | trilha baixa + impacto no fecho | **fala limpa, sem trilha**; no máximo a trilha épica lenta só depois da última palavra | Regra: sem música por cima da fala |
| Duração | 66 s | 21 a 60 s: cortar o trecho menos forte da decupagem | Teto da marca |
| Fecho | "a troca é justa, pô" | o fecho que estiver no bruto, sem palavrão na tela | Tom firme, sem gíria forçada |
| Formato | 16:9 horizontal | 16:9 1920x1080, igual à referência [CONFIRMAR se posta na horizontal]. Se precisar 9:16: recorte centrado no JP, bloco passa para o terço de cima, legenda a 72% | O estilo depende do espaço vazio ao lado |
| Ritmo | corte por frase, 1,4–7 s | igual | Já é o "corte por ideia" da marca |
| CTA | "me siga" | CTA único: "Siga @jp.andradesilva" (ou o que estiver no bruto) | CTA único do perfil |

## Não entra (e por quê)
- Palavrão na tela ou na legenda: fora do tom.
- Trilha por baixo da fala: a regra é fala limpa. O impacto do fecho vira a palavra final em dourado + 1 SFX baixo.
- Bloco em toda frase: perde a força. No máximo 1 bloco a cada ~6 s de fala (8 a 10 num vídeo de 60 s).

## Receita final (parâmetros prontos)
- **Formato:** 1920x1080, 30 fps, H.264 + AAC [CONFIRMAR 16:9].
- **Ritmo:** corte seco no início de cada frase; planos de 1,5 a 7 s; respiro ≤ 0,15 s, cortando só no silêncio.
- **Enquadramento:** planos ímpares 100%, pares 115% (crop centrado no rosto). Câmera fixa, sem zoom animado.
- **Legenda (resto da fala):** Montserrat 500, branca, minúsculas, altura ~2,2% do quadro (~24 px em 1080), centralizada a 82% da altura, sombra suave; palavra a palavra até fechar a frase (máx. 6 palavras) e limpa.
- **Bloco (frases-chave):** à esquerda, margem 8%, de 35% a 65% da altura. Linha pequena Montserrat 400 ~22 px; ênfase Lora itálica 600 ~54 px; palavra final Montserrat 800 ~54 px em **dourado**. Barra branca do tamanho da palavra por 0,15 s antes de cada palavra. Sai no corte seguinte (pode segurar 0,25 s depois do corte) ou com desfoque de 0,3 s na última.
- **Quais frases viram bloco:** a tese do gancho, uma lista, a pergunta de virada, a conclusão em contraste e o fecho.
- **SFX** (catálogo `estilos/sfx-texto/catalogo.md`), no máximo 3:
  - clique duplo do botão Seguir → `parte 2/04 pulo com quique - clique` duas vezes (pico 0,03 s), -20 dB;
  - palavra final da tese e da conclusão → `parte 2/02 palavras deslizando - whoosh curto` (pico 0,115 s), -24 dB;
  - saída com desfoque do último bloco → `parte 1/03 surge do desfoque - estalos` (pico 0,15 s), opcional.
- **Cor:** natural e quente, contraste médio, pele real; exterior do carro sem estourar.
- **Gancho:** a tese do JP no primeiro bloco nos 3 primeiros segundos, montada palavra a palavra.
- **CTA:** botão "Seguir @jp.andradesilva" com cursor clicando no "me siga" (ou no CTA do bruto).

## Tipo de vídeo do JP que combina
- Reflexão no carro, mentalidade, disciplina, "ninguém posta o começo", comparação antes x hoje.
- Fala longa de um take só, gravada na horizontal.

## A confirmar com o Breno
- O JP vai postar na horizontal (16:9) ou converto para 9:16?
- A barra fica branca ou dourada?

## Decidido pelo Breno (10/12/2026)
- Vídeo deitado dentro do 9:16: **faixas pretas** em cima e embaixo. **Sem zoom nenhum**: o vídeo fica do tamanho original.
- **A fala INTEIRA vai na lateral esquerda, em cima do vídeo** (não existe legenda embaixo). Cada frase: palavras pequenas (Montserrat 500) e a palavra mais forte da frase grande (Montserrat 800, minúscula), na ordem de leitura. As frases-chave usam o bloco editorial (com Lora itálica).
- Tudo **branco**, pequeno (escala ~52%), largura máxima ~330 px, ao lado do rosto, nunca em cima dele.
- Vídeo em pé (rosto grande): bloco no alto, fora do rosto, menor (escala ~72%) e branco.

## Decidido pelo Breno (11/12/2026)
- Conferir a legenda contra os nomes reais: o Whisper escreveu "Aguitar" no lugar de **Agatha**. Nomes próprios sempre revisados antes do render (no `specs.py`, chave `trocar`).
- Vídeo em pé de reflexão (academia): sai deste estilo e vai para a **tela dividida** (ver `gabe-tela-dividida-1/aplicacao-jp.md`).
