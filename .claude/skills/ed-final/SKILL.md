---
name: ed-final
description: "Render final do vídeo completo para o Breno terminar no CapCut, com checklist de marca e a revisão 2. Use em /ed-final, após a ed-som."
---

# ed-final

Junta tudo num vídeo só, confere e entrega (**revisão 2**). Não exporta sozinho sem as etapas anteriores aprovadas.

- **Lê:** estado e todos os arquivos de `_CLAUDE\`.
- **Escreve:** `Renders\<nome>_v01.mp4` (depois `_v02`...), nunca sobrescreve.
- **Próximo passo:** o Breno termina no CapCut (música da cartela, ajustes finais).

Se alguma etapa não estiver `concluido`, mostre qual e pare.

## Passo a passo
1. Render completo: fps e resolução originais, H.264, áudio AAC, legenda queimada.
2. **Checklist** (assista os pontos, não suponha):
   - [ ] legenda sem travessão e sem erro de grafia;
   - [ ] nada inventado: todo número, nome e CTA está na fala ou no `Docs\`; `[CONFIRMAR]` sobrando = avisar;
   - [ ] CTA único, na cartela final;
   - [ ] nunca G4; paleta azul-marinho, branco e dourado;
   - [ ] zoom ≤ 108%, ênfases ≤ 3, sons ≤ 3, sem música sob a fala;
   - [ ] nenhum trecho de "Nota pro Breno" ficou;
   - [ ] nenhuma palavra cortada no meio; começo e fim sem tranco;
   - [ ] pendências do estado resolvidas.
3. `final=aguardando_aprovacao`, versão em "Versões entregues".

## Resumo no chat
O caminho do arquivo, duração, o checklist (o que passou e o que precisa de atenção) e a lista curta do que foi feito em cada etapa.

## Revisão
Correção pelo tempo, ajuste na etapa certa (corte, animação, câmera ou som), nova versão. Aprovado: `final=concluido`, aprendizados anotados, sugira `/editar aprendizados` se houver linhas abertas.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão.
