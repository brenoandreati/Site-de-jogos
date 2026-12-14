---
name: editar
description: "Ponto de entrada da edição de vídeo do Breno (JP, Scale, Flávio): mostra em que pé está o vídeo e abre a etapa certa (ed-preparar, ed-cortes, ed-animacao, ed-camera, ed-som, ed-final). Também aplica os aprendizados (/editar aprendizados). Use em /editar, ao abrir ou retomar um vídeo, depois de um /clear, ou quando o Breno perguntar em que pé está o vídeo."
---

# editar

Fluxo: preparar → cortes (**revisão 1**) → animação → câmera → som → final (**revisão 2**)

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão.

## /editar
1. **Sem projeto:** se não existir `_CLAUDE\estado.md` na pasta do vídeo, diga que o vídeo ainda não foi iniciado e ofereça `/ed-preparar`. Se a pasta não parecer um projeto (`D:\Videos\AAAA-MM-DD_Nome\` com `Brutos\`), pergunte se o Claude Code foi aberto no lugar certo.
2. **Status:** leia `_CLAUDE\estado.md` e mostre curto: etapas, pendências, notas faladas ainda não feitas, última versão entregue e quantos aprendizados `- [ ]` estão anotados.
3. **Próximo passo:** diga qual é e pergunte se segue. Com o "sim", abra a skill da etapa e siga.
   - Etapa `aguardando_aprovacao`: o próximo passo é continuar essa etapa (aplicar a revisão), nunca pular.
   - Algo desatualizado (ex.: o corte mudou depois do plano de animação): mostre primeiro e espere a decisão.
   - O Breno pediu outra etapa ou um trecho: abra essa etapa e passe o trecho.
4. **Uma etapa por vez.** Não encadear etapas sozinho e não dar `/clear` (isso é do Breno).

| Etapa | Comando | Entrega |
|---|---|---|
| Preparar | `/ed-preparar` | estado, transcrição, notas faladas |
| Cortes | `/ed-cortes` | vídeo cortado com legenda (revisão 1) |
| Animação | `/ed-animacao` | lista aprovada no chat + render |
| Câmera | `/ed-camera` | zoom por frase + render |
| Som | `/ed-som` | lista aprovada no chat + render |
| Final | `/ed-final` | vídeo completo para o CapCut (revisão 2) |

## /editar aprendizados
Siga a seção 6 das regras comuns.

## Regras
- Não editar vídeo nem rodar scripts de etapa: isso é das skills de cada etapa.
- Só plano de edição, sem render (ex.: sem os arquivos)? Use a skill `editar-video`.
