# Editor JP (Remotion)

Monta os vídeos do JP/Scale a partir de um take decupado + transcrição com tempo por palavra.

- `JP.tsx`: composição para os estilos horizontal-reflexao-1 (bloco editorial, legenda pequena, botão Seguir) e alfredo-1 (pílula, tela cheia, palavra grande). `faixa` = vídeo deitado dentro do 9:16.
- `Talis.tsx`: composição do estilo talis-1.
- `specs.py`: o que entra na tela em cada vídeo, ancorado em palavras da fala.
- `monta.py <id>`: corta as pausas (> 0,35 s, respiro 0,15 s), gera o vídeo cortado e `props_<id>.json`.
- `quadros.py`: quadros de teste para aprovação antes do render.

Uso (pasta do projeto Remotion com `src/`, `public/jp/<take>.mp4`, `public/fonts`, `public/sfx`):
```
python3 -I monta.py v1
npx remotion render src/index.ts JP saida.mp4 --props=props_v1.json
```
Caminhos de trabalho em `monta.py` apontam para o scratchpad da sessão: ajuste `S` se mudar.
