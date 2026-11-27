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

Latar video sendiri (di-loop dan di-crop ke vertikal):

```bash
python -m klip_turbo "Judul Video" --script naskah.txt --background latar.mp4 -o hasil.mp4
```

## Contoh

Folder `examples/` berisi naskah siap pakai:

```bash
python -m klip_turbo "Planet Hujan Besi" --script examples/planet-hujan-besi.txt -o planet.mp4
python -m klip_turbo "Kopi Robusta" --script examples/kopi-robusta.txt -o kopi.mp4
python -m klip_turbo "Tari Piring" --script examples/tari-piring.txt -o tari.mp4
```

## Cara kerja

1. `klip_turbo/script.py` menyusun naskah dari topik (template hook)
   atau membaca file naskah, lalu mengestimasi durasi tiap baris.
2. `klip_turbo/tts.py` mensintesis suara Bahasa Indonesia memakai
   edge-tts. Bila tidak tersedia, render tetap jalan tanpa suara.
3. `klip_turbo/render.py` me-render latar gradien bergerak dan
   membakar judul plus subtitle (file ASS) memakai ffmpeg.

## Status

Versi 0.2. Roadmap: musik latar, pilihan gaya subtitle,
dan naskah dari model AI.

## Lisensi

MIT. Lihat file LICENSE.
