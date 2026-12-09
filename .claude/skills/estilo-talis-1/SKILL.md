---
name: estilo-talis-1
description: Aplica o estilo de edição "talis-1" (rosto alternando com cards azul-marinho com print de tela, contador de número, bloco "não é X" e virada em preto e branco) num vídeo decupado da Scale ou do JP. Use quando pedirem "edita no estilo talis 1", "estilo talis-1" ou mandarem uma decupagem citando este estilo.
---

# Estilo talis-1

Assinatura:
- Rosto ↔ card azul-marinho, planos de 2 a 3,5 s (metade do tempo em card).
- Card com ícone de linha gigante apagado + print de tela real + texto caixa alta com palavra-chave em destaque.
- Contador animado do número principal no gancho.
- Bloco "não é X, não é Y" (um card por negação).
- Virada em preto e branco na frase que muda o jogo, até o fim da fala; cartela final com CTA.

**A referência manda no ritmo e na estrutura. A Scale manda na cor, no tom, no texto e no final.**
Perfil de destino (Scale ou JP) não informado → pergunte antes de editar.

## Antes de editar, leia
0. `clientes/scale-jp/agente-edicao.md` (fonte oficial; regras inegociáveis)
1. `estilos/talis-1/estilo.md` (o estilo cru, com frames-chave)
2. `estilos/talis-1/aplicacao-scale.md` ou `aplicacao-jp.md` (a receita: é ela que manda)
3. `clientes/<cliente>/perfil-edicao.md`

## Passo a passo com a decupagem
1. Corte a fala emendada (respiro ≤ 0,15 s, só dentro do silêncio). Planos de 2 a 3,5 s alternando rosto e card.
2. Gancho: **sempre abre com o rosto do JP falando** (legenda no rosto), nunca com card/motion. O card (com contador, se houver número real) entra só depois da primeira frase. (Decisão do Breno, 09/12/2026.)
3. Cards: um por ideia; texto troca a cada meia frase, o print fica. Scale: print real de IA/planilha. JP: foto real ou B-roll em janela.
4. Zoom: punch-in de 108% por corte na frase de preço/benefício.
5. Legenda no rosto: linha pequena + 1 palavra grande (Lora itálica 600 na palavra grande, Montserrat no resto; decidido pelo Breno), fora do rosto.
6. Virada: saturação 0 a partir da frase-virada até o fim da fala.
7. Som: fala limpa; trilha épica lenta só na cartela final sem fala.
8. CTA: cartela final azul-marinho com o CTA único do perfil. Sem tela preta vazia.

## Entrega
Tudo na ordem da skill `editar-video` + render se houver os arquivos brutos.
Confira também: todo número do contador está no bruto? os prints não mostram dado de cliente? a virada P&B cai na frase certa?
