# Repositório do Breno: site + edição de vídeo

Este repo tem duas coisas separadas:
- **Site** (landing page): `index.html` e `assets/`. Ver `README.md`.
- **Edição de vídeo Scale/JP** (chat "vídeo JP"): `clientes/`, `estilos/`, `ferramentas/`, `.claude/skills/`. Regras abaixo.


## Edição de vídeo: o sistema de estilos (regra permanente)

Este repositório guarda uma **biblioteca de estilos de edição** que vira skill.
Os clientes de edição de vídeo são **Scale** e **JP**. O chat "vídeo JP" é onde os vídeos
deles são editados; ele lê daqui.

### Toda vez que o usuário mandar um vídeo de referência ("gostei desse estilo")
Rode a skill **`analisar-estilo`**, sem perguntar se é pra rodar. Ela:
1. destrincha o vídeo frame a frame (`ferramentas/destrinchar_video.py`);
2. documenta o estilo em `estilos/<nome>/estilo.md` (ritmo, cortes, zoom, legenda, B-roll, SFX, trilha, cor, gancho, CTA);
3. **mescla com Scale e JP**: escreve `estilos/<nome>/aplicacao-scale.md` e `aplicacao-jp.md`
   (o que do estilo entra, o que adapta e o que NÃO entra, respeitando a identidade de cada perfil);
4. cria a skill `.claude/skills/estilo-<nome>/SKILL.md`, pronta pra ser chamada com um vídeo decupado;
5. registra no índice `estilos/INDICE.md`, faz commit e push.

### Quando chegar um vídeo decupado + "usa o estilo X"
Rode `.claude/skills/estilo-<nome>` (ou `editar-video` se o estilo não for dito): ela lê o
perfil do cliente + a aplicação do estilo pra ele e entrega o plano de edição corte a corte
(e o vídeo renderizado quando os arquivos brutos estiverem disponíveis).

### Perfis dos clientes
- **Fonte oficial:** `clientes/scale-jp/agente-edicao.md` (DNA visual, edição, regras, checklist). Leia sempre.
- Resumos: `clientes/scale/perfil-edicao.md` e `clientes/jp/perfil-edicao.md`.
- Princípio: **a referência manda no ritmo e na estrutura; a Scale manda na cor, no tom, no texto e no final.**
  Replicar a lógica, nunca o arquivo.

### Regras de marca inegociáveis (resumo; detalhes no documento oficial)
- Nunca citar a G4.
- Nunca inventar número, data de turma, vaga, preço, link, CTA ou fala do JP → `[CONFIRMAR COM O BRENO / COM A SCALE]`.
- Paleta azul-marinho, branco e dourado; vídeo quente e natural; zero neon, glitch, shake, zoom agressivo, transição giratória.
- Fala limpa sem música por cima; SFX só com função; CTA único.
- Perfil de destino (Scale ou JP) não informado → **perguntar antes de editar**.
- Nunca entregar só o vídeo: sempre com plano de edição, para o Breno revisar.

### Regras
- A sessão é efêmera: tudo que for memória mora neste repo e precisa de commit + push
  (branch de trabalho indicada na sessão).
- Vídeos baixados ficam no scratchpad, não no repo (só entram no repo frames-chave escolhidos,
  em `estilos/<nome>/frames-chave/`, poucos e pequenos).
- Escreva em português, direto, sem enrolação.
