---
name: ed-som
description: "Coloca 2 a 3 efeitos sonoros do pack do Gabe Beraldo alinhados ao texto na tela, com volume sob a fala. Lista aprovada no chat antes do render. Use em /ed-som, após a ed-camera."
---

# ed-som

Poucos sons, cada um com função. Fala limpa, sem música por baixo.

- **Lê:** estado, `animacao.json` (quando cada texto entra), `estilos/sfx-texto/catalogo.md`.
- **Escreve:** `_CLAUDE\som.json` (tempo, arquivo, volume, motivo), `Renders\<nome>_som_v01.mp4`.
- **Próximo passo:** `/ed-final`

## Ofício
- **Só o pack** do catálogo (arquivos em `D:\Ferramentas\edicao\sons\`; nunca no repositório).
  - os 6 **"Usar"**: livres;
  - os 5 **"Com cuidado"**: só no caso que o catálogo indica;
  - os 4 **"Não entra"**: nunca.
- **2 a 3 por vídeo.** Cada um com função: o gancho, a ênfase mais forte, a cartela de CTA. Nunca a cada corte.
- **Pico no quadro do texto** (o quadro em que ele aparece), não no começo do arquivo de som.
- **Volume:** -18 a -24 dB sob a fala. A fala sempre ganha.
- Faltou o som certo no pack: fica sem e avisa.
- **Sem música sob a fala.** A música da cartela final o Breno escolhe no CapCut.

## Passo a passo
1. Lista curta no chat: `S01 · 0:01.20 · <som> · -20 dB · gancho`.
2. Espere o "ok". Ajustes pelo número.
3. Mixe (ffmpeg `adelay` + `volume` + `amix`, sem normalizar a fala) e renderize. **Primeira vez:** confira o pico de um som no quadro certo antes do vídeo inteiro.
4. `som=aguardando_aprovacao`. Aprovado: `som=concluido`.

## Regras
Leia `../editar/regras-comuns.md` uma vez por sessão.
