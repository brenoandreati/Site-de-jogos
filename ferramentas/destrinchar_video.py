#!/usr/bin/env python3
"""Destrincha um vídeo de referência para análise de estilo de edição.

Uso:
  python3 -I ferramentas/destrinchar_video.py <arquivo-ou-link> <pasta-saida> [--fps 4]

Gera em <pasta-saida>:
  video.mp4            cópia/download do vídeo
  info.json            duração, resolução, fps, áudio
  cortes.json          tempo de cada corte detectado + duração de cada plano
  frames/              frames numerados a --fps por segundo (f_0001_t0.25.jpg ...)
  cortes/              1 frame logo depois de cada corte
  folhas/              folhas de contato (grade 4x4 com o tempo escrito) para ver rápido
  audio.wav            áudio mono 16 kHz (para transcrever)
  volume.json          volume por janela de 0,25 s (picos = batida / SFX / ênfase)
  resumo.txt           números principais (cortes por segundo, plano médio etc.)
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    src, out = args[0], Path(args[1])
    fps = 4.0
    if "--fps" in args:
        fps = float(args[args.index("--fps") + 1])
    out.mkdir(parents=True, exist_ok=True)
    video = out / "video.mp4"

    # 1. obter o vídeo
    if re.match(r"https?://", src):
        r = run(["yt-dlp", "-f", "bv*+ba/b", "--merge-output-format", "mp4",
                 "-o", str(video), src])
        if r.returncode != 0:
            print("Falha no download:\n", r.stderr[-2000:])
            sys.exit(2)
    else:
        run(["ffmpeg", "-y", "-i", src, "-c", "copy", str(video)])
        if not video.exists() or video.stat().st_size == 0:
            run(["ffmpeg", "-y", "-i", src, str(video)])

    # 2. info
    p = run(["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", str(video)])
    meta = json.loads(p.stdout)
    vs = next(s for s in meta["streams"] if s["codec_type"] == "video")
    num, den = vs.get("r_frame_rate", "30/1").split("/")
    info = {
        "duracao_s": round(float(meta["format"]["duration"]), 2),
        "largura": vs["width"], "altura": vs["height"],
        "fps": round(float(num) / float(den), 2),
        "tem_audio": any(s["codec_type"] == "audio" for s in meta["streams"]),
    }
    (out / "info.json").write_text(json.dumps(info, indent=2))
    dur = info["duracao_s"]

    # 3. cortes (detecção de cena)
    r = run(["ffmpeg", "-i", str(video), "-vf",
             "select='gt(scene,0.28)',showinfo", "-an", "-f", "null", "-"])
    tempos = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]
    limites = [0.0] + tempos + [dur]
    planos = [{"inicio": limites[i], "fim": limites[i + 1],
               "dur": round(limites[i + 1] - limites[i], 2)}
              for i in range(len(limites) - 1)]
    (out / "cortes.json").write_text(json.dumps({"cortes": tempos, "planos": planos}, indent=2))

    # 4. frames
    (out / "frames").mkdir(exist_ok=True)
    run(["ffmpeg", "-y", "-i", str(video), "-vf",
         f"fps={fps},scale=540:-2", "-q:v", "4", str(out / "frames" / "f_%04d.jpg")])
    for f in sorted((out / "frames").glob("f_*.jpg")):
        n = int(f.stem.split("_")[1])
        f.rename(f.with_name(f"f_{n:04d}_t{(n - 1) / fps:.2f}.jpg"))

    (out / "cortes").mkdir(exist_ok=True)
    for i, t in enumerate([0.0] + tempos):
        run(["ffmpeg", "-y", "-ss", str(min(t + 0.05, dur - 0.05)), "-i", str(video),
             "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "3",
             str(out / "cortes" / f"corte_{i:03d}_t{t:.2f}.jpg")])

    # 5. folhas de contato 4x4 com o tempo escrito
    (out / "folhas").mkdir(exist_ok=True)
    draw = ("drawtext=text='%{pts\\:hms}':x=8:y=8:fontsize=28:"
            "fontcolor=yellow:box=1:boxcolor=black@0.6")
    run(["ffmpeg", "-y", "-i", str(video), "-vf",
         f"fps={fps},scale=270:-2,{draw},tile=4x4:padding=4",
         "-q:v", "4", str(out / "folhas" / "folha_%03d.jpg")])

    # 6. áudio e volume
    if info["tem_audio"]:
        run(["ffmpeg", "-y", "-i", str(video), "-ac", "1", "-ar", "16000", str(out / "audio.wav")])
        r = run(["ffmpeg", "-i", str(out / "audio.wav"), "-af",
                 "asetnsamples=4000,astats=metadata=1:reset=1,"
                 "ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"])
        vals = [float(v) if v not in ("-inf", "inf") else -90.0
                for v in re.findall(r"RMS_level=(-?[\d.inf]+)", r.stderr)]
        vol = [{"t": round(i * 0.25, 2), "db": round(v, 1)} for i, v in enumerate(vals)]
        (out / "volume.json").write_text(json.dumps(vol))

    # 7. resumo
    durs = [pl["dur"] for pl in planos]
    resumo = [
        f"Duração: {dur}s | {info['largura']}x{info['altura']} | {info['fps']} fps",
        f"Cortes detectados: {len(tempos)} | planos: {len(planos)}",
        f"Cortes por segundo: {len(tempos) / dur:.2f}",
        f"Plano médio: {sum(durs) / len(durs):.2f}s | menor: {min(durs):.2f}s | maior: {max(durs):.2f}s",
        f"Ritmo 1ºs 3s: {sum(1 for t in tempos if t < 3)} cortes",
        "Obs.: zoom digital, legenda que troca e B-roll sobreposto NÃO contam como corte aqui;",
        "      confira nas folhas/ e frames/.",
    ]
    (out / "resumo.txt").write_text("\n".join(resumo) + "\n")
    print("\n".join(resumo))
    print(f"\nPronto em {out}")


if __name__ == "__main__":
    main()
