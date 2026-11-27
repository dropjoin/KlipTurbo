"""Antarmuka baris perintah KlipTurbo."""

from __future__ import annotations

import argparse
import os
import tempfile

from . import __version__
from .render import render
from .script import buat_naskah, baca_naskah_file, estimasi_durasi
from .tts import buat_suara


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="klip-turbo",
        description="Buat video pendek vertikal dari topik atau naskah.",
    )
    parser.add_argument("topik", nargs="?", default="", help="topik video")
    parser.add_argument("-o", "--output", default="klip.mp4", help="file keluaran")
    parser.add_argument("--script", help="file naskah sendiri, satu baris satu subtitle")
    parser.add_argument("--voice", default="id-ID-ArdiNeural", help="suara edge-tts")
    parser.add_argument("--no-voice", action="store_true", help="render tanpa suara")
    parser.add_argument("--background", help="video latar sendiri (mp4/mov/webm)")
    parser.add_argument("--version", action="version", version=f"KlipTurbo {__version__}")
    args = parser.parse_args(argv)

    if args.script:
        baris = baca_naskah_file(args.script)
        judul = args.topik or "KlipTurbo"
    else:
        if not args.topik:
            parser.error("isi topik, atau pakai --script")
        baris = buat_naskah(args.topik)
        judul = args.topik

    durasi = estimasi_durasi(baris)

    with tempfile.TemporaryDirectory() as tmp:
        audio = None
        if not args.no_voice:
            audio = buat_suara(" ".join(baris), os.path.join(tmp, "suara.mp3"), args.voice)
            if audio is None:
                print("Suara tidak tersedia, render lanjut tanpa suara.")
        out = render(
            judul, baris, durasi, args.output, audio,
            os.path.join(tmp, "klip.ass"), args.background,
        )

    print(f"Selesai: {out} ({sum(durasi):.1f} detik, {len(baris)} baris)")
    return 0
