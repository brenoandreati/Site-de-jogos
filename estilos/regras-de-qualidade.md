# Regras de qualidade (valem para TODO vídeo do JP e da Scale)

Origem: Reel de @gabeberaldo "4 coisas que fazem o meu Claude editar vídeo melhor" (enviado em 10/12/2026).
O Breno pediu para aplicar em todos os vídeos. Estilo visual do mesmo vídeo: `gabe-tela-dividida-1`.

## 1. Área de segurança (nada importante fora dela)
Medidas para 1080x1920 (9:16), mostradas no vídeo:

| Borda | Zona morta | Por quê |
|---|---|---|
| Topo | 220 px | nome do perfil, ícones do Reels |
| Base | 450 px | legenda do post, botões, barra de áudio |
| Laterais | 35 px cada | corte de tela, botões da direita |

- Legenda, texto, card, número e CTA ficam dentro do retângulo `x 35..1045`, `y 220..1470`.
- Na direita, evite também a faixa dos botões (curtir, comentar) entre y ~1100 e 1470: mantenha texto centralizado ou à esquerda.
- 16:9 (1920x1080) no feed: margem de 5% em toda a volta (96 px nas laterais, 54 px em cima e embaixo).
- Conferir em 3 ou 4 frames de teste antes do render (regra do kit), com a grade da zona morta por cima.

## 2. Princípios de motion (nada de animação "de PowerPoint")
- **Curva de movimento**: nunca linear. Entrada = rápida e freia no fim (ease-out, ex.: cubic-bezier(0.16, 1, 0.3, 1), 0,3 a 0,5 s). Saída = acelera (ease-in, 0,2 a 0,3 s). Varie: nem tudo no mesmo ritmo.
- **Motion blur** em todo elemento que se move rápido (desfoque na direção do movimento, só durante o movimento). No Remotion: `<Trail>`/`CameraMotionBlur`; no ffmpeg/CapCut: desfoque direcional de 0,1 a 0,2 s.
- **Ponto de ancoragem**: escala e giro saem do ponto que faz sentido (texto alinhado à esquerda cresce da esquerda; botão cresce do centro; card que sobe ancora na base).
- 30 fps no mínimo na animação (o "sem princípios" do vídeo era 8 fps e linear: é o que NÃO fazer).
- Dentro da marca: nada de shake, glitch, giro. Motion blur e easing deixam suave, não agressivo.

## 3. Brand book manda (não inventar cor nem fonte)
- Cores e fontes só do `clientes/scale-jp/agente-edicao.md`: azul-marinho, branco/off-white, dourado; Montserrat (+ Lora itálica onde o estilo pede).
- Logo e artes oficiais do perfil, nunca recriadas. Falta arte? `[CONFIRMAR COM O BRENO / COM A SCALE]`.

## 4. Biblioteca de animações aprovadas
- Só usar animação que já foi aprovada pelo Breno (lista em `estilos/biblioteca-animacoes.md`).
- Animação nova: mostrar antes em frame/clipe curto; aprovada entra na lista, reprovada vai para "descartadas" com o motivo.
