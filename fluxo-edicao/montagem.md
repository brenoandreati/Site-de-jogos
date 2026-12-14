# Montagem do fluxo de edição

Fase atual: 6 (teste num clipe curto) · Atualizado em 14/12/2026
Retomar com `/fluxo-de-edicao`. Este arquivo é o caderno da montagem.

## Ambiente
- PC do Breno (onde o fluxo roda de verdade): Windows, Xeon E5-2666 v3, 16 GB, GTX 750 Ti (fraca, não usar GPU), C: sempre cheio, tudo no D:. FFmpeg em D:\Ferramentas\ffmpeg\bin. Node e Python presentes. AV Editor com whisper.cpp local já instalado.
- Sessão na nuvem: Linux, Python 3.13, FFmpeg 6.1, Node 22, sem GPU. Não vê os arquivos do PC.
- Instalado nesta montagem: nada ainda.

## Decisões
- Revisão: CapCut. O CapCut não importa projeto de fora, então o Claude entrega vídeo renderizado (cortes, legenda, câmera, som) e o Breno termina no CapCut.
- Tipo e formato: pessoa falando para a câmera (JP, Flávio, Breno). Vertical 9:16 principal; horizontal 16:9 para carro e reflexão. Cortes de 7 a 20 s e reels até 90 s. iPhone; taxa de quadros lida de cada arquivo, nunca suposta.
- Pastas: projeto `D:\Videos\AAAA-MM-DD_Nome\` com `Brutos\` (intocável), `Docs\`, `Renders\` (versões _v01, _v02) e `_CLAUDE\` (trabalho do Claude). Ferramentas em `D:\Ferramentas\edicao\`. Skills, perfil e este caderno no repositório Site-de-jogos (público: nada sensível, nenhum vídeo).
- Transcrição: whisper.cpp do AV Editor (local, grátis; large-v3-turbo + DTW + silencedetect, tempo por palavra). Depois de transcrever, procurar trechos com som e sem palavra e retranscrever (take engolido).
- Notas faladas: "Nota pro Breno" ... "Fim da nota". A etapa preparar acha, a etapa certa executa e o trecho sai do corte. Avisado ao JP e ao Flávio pela aba Roteiros da Central.
- Animação: Remotion do AV Editor (legenda JP, título com rótulo, cartões azul-marinho, zoom por frase, já com cor e fonte da Scale). Densidade: gancho nos 2 a 3 primeiros s (texto de promessa, contador se houver número real); meio só ênfase, uma camada por frase (palavra grande dourada, pílula ou cartão); fim com cartela de CTA único. Nunca neon, glitch, shake, zoom agressivo, transição giratória.
- Legenda: queimada no vídeo, palavra por palavra no estilo JP.
- Câmera: zoom por frase alternando 100% e 108% com aproximação lenta (disfarça o jump cut); ênfase de 108% na frase mais forte, máx. 2 ou 3 por vídeo; nunca acima de 108%, sem shake nem zoom rápido. Sem seguir rosto, exceto horizontal virando vertical (o recorte acompanha o rosto). Com cartão entrando, câmera parada.
- Som: só o pack de texto do Gabe Beraldo (`estilos/sfx-texto/catalogo.md`; wav no Drive, no PC em D:\Ferramentas\edicao\sons\, nunca no repositório). Usar os 6 "Usar", os 5 "Com cuidado" só no caso indicado, nunca os 4 "Não entra". Máx. 2 ou 3 por vídeo, pico no quadro do texto, -18 a -24 dB sob a fala. Faltou som no pack: fica sem e avisa. Sem música sob a fala; música da cartela final o Breno escolhe no CapCut.
- Cortes: entra quase sempre DECUPADO (um vídeo só exportado do CapCut, takes já escolhidos e em ordem). Nesse caso: respeitar seleção e ordem, só acabamento fino (pausas até 0,15 s cortando dentro do silêncio, "éé" e recomeço claros, nunca cortar antes do fim da palavra). Na dúvida não corta e marca. Raramente vem só bruto: aí etapa completa (escolhe takes, segue as notas faladas) e mostra a escolha antes de seguir. Troca de take em corte seco. Roteiro só para reconhecer takes e grafia.
- Revisões: no CapCut/assistindo, em 2 momentos: depois dos cortes (vídeo cortado com legenda) e no final (completo). Planos de animação e de som aprovados só pelo chat, em lista curta. Correção pelo chat com o tempo ("0:12, tira o zoom").
- Nomes: skill mestra `/editar`; etapas com prefixo `ed-` (ex.: `/ed-cortes`).

## Perfil
- Scale/JP: já existe em `clientes/scale-jp/agente-edicao.md` (documento oficial), `clientes/scale/` e `clientes/jp/` (perfis), e nos estilos analisados de `estilos/` (talis-1, alfredo-1, gabe-*, horizontal-reflexao-1). Fase 3 (referências) considerada feita: o perfil do fluxo aponta para esses arquivos. Referência nova continua entrando pela skill `analisar-estilo`.

## Fluxo aprovado (14/12)
`/editar` (mestra) → `/ed-preparar` → `/ed-cortes` (revisão 1) → `/ed-animacao` → `/ed-camera` → `/ed-som` → `/ed-final` (revisão 2).
Etapa de assets removida: prints vêm do Breno e a ed-animacao pergunta o que faltar. A skill `editar-video` continua para plano sem render.

## Skills escritas (`.claude/skills/`)
- [x] editar/regras-comuns.md (estado em `_CLAUDE\estado.md`, caderno em `fluxo-edicao/aprendizados.md`)
- [x] editar (mestra)
- [x] ed-preparar, ed-cortes, ed-animacao, ed-camera, ed-som, ed-final
- Scripts: nenhum escrito ainda. Cada etapa escreve o que faltar na primeira vez, no PC (`D:\Ferramentas\edicao\scripts\`), reaproveitando o AV Editor.

## Próximo passo
Fase 6: testar o fluxo inteiro num vídeo decupado de 1 a 3 min, no PC do Breno.
