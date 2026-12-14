# Regras comuns das skills ed-*

Lidas uma vez por sessão por todas as skills de edição. Mudou uma regra geral? Mude aqui, não em cada skill.

- **Ferramentas (PC do Breno):** `D:\Ferramentas\edicao\` (scripts em `scripts\`, sons do pack em `sons\`). FFmpeg em `D:\Ferramentas\ffmpeg\bin`. AV Editor em `D:\Projetos\av-editor` (whisper.cpp, Remotion com o padrão JP).
- **Perfil (neste repositório):** `clientes/scale-jp/agente-edicao.md` (fonte oficial, ler sempre), `clientes/scale/perfil-edicao.md`, `clientes/jp/perfil-edicao.md`, estilos em `estilos/` (índice em `estilos/INDICE.md`), sons em `estilos/sfx-texto/catalogo.md`.
- **Projeto do vídeo:** `D:\Videos\AAAA-MM-DD_Nome\` com `Brutos\` (intocável), `Docs\`, `Renders\` e `_CLAUDE\` (tudo que o Claude gera).

## 1. Conversa e segurança
- Falar com o Breno em português, curto, sem travessão.
- Nunca mover, renomear ou apagar nada em `Brutos\`. Tudo o que o Claude gera fica em `_CLAUDE\`; o que vai para o Breno revisar fica em `Renders\`.
- Nunca sobrescrever um arquivo entregue: versão nova (`_v01`, `_v02`...).
- C: do PC vive cheio: temporários em `_CLAUDE\tmp\`, nunca no C:.
- Taxa de quadros e formato sempre lidos do arquivo (ffprobe), nunca supostos.

## 2. Regras de marca (inegociáveis; detalhes no documento oficial)
- Nunca citar a G4.
- Nunca inventar número, data, vaga, preço, link, CTA ou fala. Faltou: `[CONFIRMAR COM O BRENO]`.
- Paleta azul-marinho, branco e dourado; vídeo quente e natural. Nunca neon, glitch, shake, zoom acima de 108%, transição giratória.
- Fala limpa sem música por cima. SFX só com função. CTA único.
- Perfil (Scale ou JP) não informado: perguntar antes de editar.
- Nunca entregar só o vídeo: sempre com a lista curta do que foi feito, para o Breno revisar.

## 3. Estado do vídeo (`_CLAUDE\estado.md`)
Um arquivo curto, lido no começo de cada etapa e atualizado no fim:
```
Perfil: JP | Scale        Estilo: <nome ou padrão>      Formato: 9:16 | 16:9
Entrada: decupado | bruto  FPS: <lido>                  Duração: <lida>
Etapas: preparar=concluido cortes=aguardando_aprovacao animacao=pendente camera=pendente som=pendente final=pendente
Notas faladas: <tempo · o que pede · etapa que executa · feita?>
Pendências:
- [ ] <etapa> · <pedido ainda não aplicado>
Versões entregues: <arquivo · data>
```
Status possíveis: `pendente`, `em_andamento`, `aguardando_aprovacao`, `concluido`.

## 4. Caderno de aprendizados (`fluxo-edicao/aprendizados.md`, neste repositório)
Anotar na hora, durante a revisão, toda correção ou preferência que vale para outros vídeos:
- "zoom mais sutil", "esse som ficou ótimo": **anota**;
- "tira essa frase": **não anota** (só deste vídeo);
- na dúvida, anota com "(talvez só deste vídeo)".

Formato: `- [ ] <etapa> · <o que foi pedido, com contexto> · <dd/mm>`. Aplicado: `- [x] … → <onde entrou>`; só daquele vídeo: `- [-] …`. Nunca apagar linhas. Anotar não é mudar: as skills só mudam quando o Breno pedir (seção 6). Commit + push depois de anotar (sessão efêmera).

## 5. Trechos e fechar uma etapa
- Cortes e plano de animação olham o vídeo inteiro. Câmera e som podem ir por trecho ("até 0:40").
- **Correção pelo tempo:** "0:12, tira o zoom" vale no vídeo da última versão entregue. Ajustar só o que foi citado e gerar versão nova.
- **Pendência:** pedido ainda não aplicado entra na hora em Pendências do estado.
- **Fechar a etapa:** marcar `concluido`, dizer quantos aprendizados ficaram anotados e sugerir `/clear` + `/editar`.

## 6. Aplicar os aprendizados (quando o Breno pedir: `/editar aprendizados`)
1. Ler as linhas `- [ ]` do caderno.
2. Propor onde cada uma entra: gosto vai para o perfil (`clientes/...`, `estilos/...`); ofício (vale para qualquer vídeo) vai para a skill da etapa; o que vale para todas vai para este arquivo.
3. O Breno filtra. Gravar só o aprovado e marcar cada linha.
