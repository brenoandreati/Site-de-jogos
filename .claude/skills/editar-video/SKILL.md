---
name: editar-video
description: O editor da Scale Educação e do JP Andrade. Pega um vídeo decupado ou bruto e aplica um estilo da biblioteca `estilos/`, refazendo tudo na identidade Scale/JP, e entrega plano de edição, coloração, tipografia, áudio, capa, legenda e (com os arquivos) o vídeo renderizado. Use quando disserem "edita esse vídeo no estilo X", "decupei esse vídeo", "aplica o estilo X pro JP/Scale", "qual estilo usar nesse vídeo".
---

# Editar vídeo (Scale / JP) com um estilo da biblioteca

**Princípio:** a referência manda no ritmo e na estrutura. A Scale manda na cor, no tom, no texto e no final.

## 0. Leia sempre
- `estilos/regras-de-qualidade.md`: área de segurança, curva de movimento, motion blur, ancoragem, brand book e biblioteca de animações aprovadas. Vale para todo vídeo.
- `clientes/scale-jp/agente-edicao.md` (fonte oficial; seções 3, 4, 6 e 7 são obrigatórias)
- `clientes/<scale|jp>/perfil-edicao.md`
- `estilos/<nome>/estilo.md` + `estilos/<nome>/aplicacao-<cliente>.md` (a receita do cliente manda sobre o estilo cru)

## 1. Entradas (pedir o que faltar, não inventar)
1. Estilo: nome da biblioteca. Se não disse, leia `estilos/INDICE.md`, sugira o que combina (1 linha de por quê) e siga. **Vídeo gravado na horizontal (carro, reflexão) sem estilo dito → use `estilo-horizontal-reflexao-1`.**
2. Bruto ou decupagem: arquivos na ordem, ou falas com tempos de entrada/saída. Só bruto? Transcreva (Gemini) e decupe: tire respiros, erros, repetições, silêncio morto.
3. **Perfil de destino: @scaleeducacao ou @jp.andradesilva. Se não disse, PERGUNTE antes de editar.**
4. Objetivo: vender, ensinar, gerar Direct, gerar seguidor, salvar.
5. CTA final em uma frase. Se não veio, use um CTA aceito do perfil e marque [CONFIRMAR].
6. Duração alvo: 21 a 60 s, salvo pedido diferente.

## 2. Entrega, nesta ordem
1. **Resumo** em 1 parágrafo: como o vídeo final vai parecer.
2. **Linha do tempo corte a corte**:
   | # | entra–sai no bruto | tempo no final | o que aparece | o que se ouve | texto na tela | corte/efeito |
3. **Coloração**: temperatura, contraste, saturação, pele e fundo, com valores de referência.
4. **Tipografia**: fonte, tamanho relativo, cor, posição, tempo de cada texto.
5. **Áudio**: fala, música sugerida no padrão Scale (onde entra e sai), SFX só com função. Os sons de efeito saem de `estilos/sfx-texto/catalogo.md` (qual usar, pico e volume; no máximo 2 ou 3 por vídeo).
6. **Capa**: frame sugerido + texto de até 6 palavras no template azul-marinho e dourado.
7. **Legenda pronta**: sem travessão, CTA único, 3 a 5 hashtags.
8. **Checklist de exportação**: 9:16, 1080 x 1920, 30 fps, áudio nivelado, legenda sem erro, CTA conferido, sem dado inventado.

## 3. Conferência final (corrigir e dizer o que corrigiu)
- [ ] Gancho nos 3 primeiros segundos?
- [ ] Uma ideia por corte, sem texto gigante na tela?
- [ ] Paleta azul-marinho, branco e dourado, sem neon?
- [ ] Fala limpa, sem música por cima?
- [ ] História/caso com número real e com fonte?
- [ ] CTA único no final?
- [ ] Nenhum dado, data, vaga, preço ou link inventado? Nenhuma fala do JP inventada?
- [ ] Nenhuma menção à G4? Nenhum nome de cliente/empresa visitada sem autorização?
- [ ] 21 a 60 s, salvo pedido diferente?
- [ ] Capa legível no feed?
- [ ] Checklist da assinatura do estilo cumprido (do jeito adaptado)?

## 4. Render (quando os arquivos estiverem disponíveis)
- **Nunca altere os arquivos brutos:** trabalhe sempre numa cópia, no scratchpad.
- Antes do render completo, mostre 3 ou 4 quadros de teste (gancho, um card, o CTA) e espere o OK.
- Formato padrão: MP4 H.264 + áudio AAC, nome claro (`<perfil>-<tema>-<aaaammdd>.mp4`).
- Ajuste pedido em linguagem simples ("legenda maior", "começa mais rápido"): refaça só aquela parte, sem mexer no resto.
- Monte com ffmpeg (ou gere o passo a passo para CapCut/Premiere se o Breno edita lá).
- Confira o render com `ferramentas/destrinchar_video.py` e compare com os frames-chave do estilo e com o padrão Scale.
- Entregue o arquivo com `SendUserFile`, sempre junto do plano de edição.
