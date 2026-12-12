# gabe-linha-editorial: a linha editorial inteira do @gabeberaldo

Referência: 12 Reels do @gabeberaldo (série "Editando com o Claude", 17/11 a 03/12/2026), enviados pelo Breno em 12/12/2026,
mais a análise de legendas e conteúdo que ele mandou junto. Em 12/12 chegou também o vídeo de soundFX + texto
(parte 1, 23 s): as 7 combinações são as da parte 1 do pack, já medidas em `sfx-texto/catalogo.md` (interface de linha do
tempo simulada, texto em cima e o som embaixo, 1 combinação a cada ~3 s). Complementa `gabe-tela-dividida-1` (1 vídeo só).
Medido aqui com `ferramentas/destrinchar_video.py` a 2 fps. Duração dos 12: 29,6 s a 115,9 s (mediana ~48 s).

## Tabela curta (Passo 1)
| Item | Como é |
|---|---|
| Estrutura | Gancho (frase forte ou tela-título com lista numerada) → itens 1 a 1 → bloco tipográfico de CTA no meio → resto → resumo/grade final |
| Ritmo | Fala em jump cut sem respiro; troca de camada a cada 2 a 6 s (o detector só pega 0,02 a 0,22 corte/s porque a "troca" é de camada, não de plano) |
| Texto na tela | Legenda pequena minúscula palavra a palavra + blocos tipográficos gigantes em tela cheia + listas que se montam |
| Música e SFX | Trilha baixa contínua; SFX colado na entrada de cada texto |
| Enquadramento | Celular: carro, sofá, escritório. Rosto na metade de baixo quando tem tela em cima |
| 3 primeiros s | Promessa direta ("não edite mais nenhum vídeo com o Claude antes de...") ou título + data |
| Manter | Lista que se monta com o item atual em destaque; legenda palavra a palavra com 1 palavra de cor; tela dividida demo em cima / rosto embaixo |
| Descartar | Troca por follow; transições pesadas (fogo, estilhaço, poeira, glitch, neon); laranja/preto da marca dele |

## Os 5 formatos que se repetem (com tempo e frame-chave)
1. **Opinião/fala no carro** (frames-chave/01). Um take, legenda branca minúscula ~50 px (em 1080), no peito
   (~62% da altura), centralizada, até 4 palavras; a palavra seguinte já aparece apagada e acende ao ser dita
   (v1 0:00 a 0:04). Aos 4 s entra tela cheia com print do site (gravação de tela) e a legenda continua embaixo.
2. **Bloco tipográfico em tela cheia** (frames-chave/02, v1 0:16 a 0:24). Fundo off-white ou cor da marca,
   frase montada palavra a palavra misturando peso fino e extra negrito, tamanhos e alinhamentos diferentes;
   a palavra-chave ganha caixa de cor atrás ("EDITANDO", "EM TROCA:"). Uma frase a cada ~1,5 s. Fecha com botão
   "Seguindo" e cursor clicando.
3. **Bruto x editado** (frames-chave/03, v7). Título no topo "COMO O CLAUDE EDITA MEUS VÍDEOS" + data 29.11.26,
   janela "BRUTO" (cinza, sem legenda) em cima e "EDITADO PELO CLAUDE" embaixo, o tempo todo lado a lado.
   Legenda do editado: frase pequena + palavra grande (serifa itálica + sem serifa negrito).
4. **Lista que se monta** (frames-chave/04, v12 0:26 a 0:32). Título "ferramentas" + contador em bolinha de cor (5);
   cada item entra com ícone em quadrado arredondado de cor + nome + 1 linha de descrição; o item anterior fica com
   ícone preto (progresso). Legenda minúscula embaixo com a palavra-chave em cor. Avatar desenhado no canto.
5. **Gancho em lista numerada** (frames-chave/05, v4): número gigante + "COISAS QUE FAZEM O MEU CLAUDE EDITAR VÍDEO
   MELHOR" sobre o rosto; vídeos de catálogo (20 animações, 4/6 transições) com a lista numerada fixa ao lado e o item atual destacado.

Tela dividida com legenda na emenda: frames-chave/06 (já documentada em `gabe-tela-dividida-1`).

## Legenda (o padrão dele)
- Sans geométrica média, minúscula, branca (ou preta no fundo claro), 1 linha, centralizada.
- Palavra a palavra com a próxima apagada; 1 palavra por frase na cor de destaque.
- Nunca em cima do rosto; nunca na faixa de baixo (área segura).

## Assinatura (se tirar, deixa de ser esse estilo)
1. Lista numerada que se monta, com progresso visível.
2. Bloco tipográfico de pesos misturados com caixa de cor na palavra-chave.
3. Legenda pequena palavra a palavra com 1 destaque de cor.
4. Demonstração real na tela (print, gravação de tela, bruto x editado).

## Como reproduzir
Remotion (`ferramentas/editor-jp/JP.tsx`): legenda (`Legenda`), blocos (`BlocoView`), tela dividida (`dividida`),
foto em janela (`fotos`). A lista que se monta ainda não existe no editor: é o próximo componente a fazer.
