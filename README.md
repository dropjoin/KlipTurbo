# KlipTurbo

Generator video pendek vertikal (1080x1920) dari topik atau naskah,
Bahasa Indonesia, jalan lokal pakai Python dan ffmpeg.

Kasih topik, KlipTurbo menyusun naskah hook, mensintesis suara
(opsional, edge-tts), lalu me-render MP4 dengan judul dan subtitle
yang dibakar langsung ke video.

## Cara pakai

Butuh Python 3.10+ dan ffmpeg.

```bash
pip install -r requirements.txt   # opsional, hanya untuk suara
python -m klip_turbo "planet hujan besi" -o planet.mp4
```

Naskah sendiri (satu baris = satu subtitle):

```bash
python -m klip_turbo "Judul Video" --script naskah.txt -o hasil.mp4
```

Tanpa suara:

```bash
python -m klip_turbo "kopi robusta" --no-voice -o kopi.mp4
```

## Cara kerja

1. `klip_turbo/script.py` menyusun naskah dari topik (template hook)
   atau membaca file naskah, lalu mengestimasi durasi tiap baris.
2. `klip_turbo/tts.py` mensintesis suara Bahasa Indonesia memakai
   edge-tts. Bila tidak tersedia, render tetap jalan tanpa suara.
3. `klip_turbo/render.py` me-render latar gradien bergerak dan
   membakar judul plus subtitle (file ASS) memakai ffmpeg.

## Status

Versi 0.1. Roadmap: latar dari foto/video sendiri, musik latar,
pilihan gaya subtitle, dan naskah dari model AI.

## Lisensi

MIT. Lihat file LICENSE.
