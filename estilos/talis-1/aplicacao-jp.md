# Estilo talis-1 → JP (@jp.andradesilva)

**Encaixe:** bom para **história com virada**. A alternância rosto ↔ card e a passagem para preto e branco funcionam muito bem para "o que eu fazia antes / o que mudou". Para tutorial puro, o lugar é a Scale.

## Mantém
- Rosto ↔ card, planos de 2 a 3,5 s.
- Contador animado do número da história (só número que está no bruto: ex. "R$ 164", "7 m²", "16 horas").
- Bloco "não é X, não é Y" (ex.: "não foi sorte, não foi talento...", só se estiver na fala).
- **Virada P&B:** o passado em preto e branco ou a frase-virada em P&B, conforme a história.

## Adapta
| Elemento | Na referência | No JP | Por quê |
|---|---|---|---|
| Cor | card azul petróleo | azul-marinho + dourado; vídeo quente | paleta oficial |
| Fonte | serifa itálica | Montserrat + Lora itálica só na palavra-chave | assinatura do estilo, sem perder a legibilidade |
| Prints | telas de software | fotos reais do JP (arquivo, empresa, família só se autorizado) ou B-roll dos cenários dele | JP pesa para história, não tela |
| Cenário | poltrona clássica | sofá, carro, escritório, academia | cenários do JP |
| Música | trilha discreta | fala limpa; trilha épica lenta só no fim sem fala | regra |
| CTA | vídeo completo | "Siga @jp.andradesilva" ou "compartilha para alguém não desistir" | CTA do perfil |

## Não entra
- Tela preta vazia, trilha sob a voz, logo de terceiro, números da referência.

## Receita final
- Igual à da Scale (`aplicacao-scale.md`), trocando os prints por foto/B-roll real em janela no card, e com o P&B aplicado ao trecho do passado ou à frase-virada.

## Tipo de vídeo do JP que combina
- "Ninguém posta o começo" (R$ 164, sala de 7 m²) com virada para o hoje.
- Disciplina e longo prazo com 1 número forte.
- Caso capixaba com dado (cards com número e foto em P&B).

## A confirmar
- Quais números e fotos da história podem aparecer (só os que estão no bruto).


## Decisão do Breno (09/12/2026): abertura
O vídeo sempre começa com o rosto do JP falando, com a legenda no rosto. O motion (card azul-marinho, contador) entra só depois da primeira frase. Nunca abrir direto no card.


## Decisão do Breno (10/12/2026): nada em cima do rosto
Legenda e motion nunca ficam no rosto. Quando o JP aparece mais baixo no quadro (ex.: sala de parede branca), desça a legenda do rosto para o peito (`legTop` 1380 no Talis.tsx) e confira num quadro antes de renderizar. Se o estilo alfredo-1 obrigar as pílulas a ficarem em cima do rosto, use o talis-1 nesse vídeo.

## Decidido pelo Breno (11/12/2026)
- Reflexão curta ("tudo que você adia cobra juros"): pode sair **simples, só com legenda**, sem cards nem motion. Usar a composição JP sem blocos e sem zoom.
