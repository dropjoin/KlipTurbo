"""Render video vertikal 1080x1920 dengan ffmpeg.

Latar: gradien bergerak (sumber lavfi "gradients"), fallback warna polos
bila sumber itu tidak tersedia. Judul dan subtitle dibakar memakai file
ASS supaya timing per baris presisi.
"""

from __future__ import annotations

import subprocess

LEBAR, TINGGI = 1080, 1920


def _waktu_ass(detik: float) -> str:
    jam = int(detik // 3600)
    menit = int((detik % 3600) // 60)
    sisa = detik % 60
    return f"{jam}:{menit:02d}:{sisa:05.2f}"


def buat_ass(judul: str, baris: list[str], durasi: list[float]) -> str:
    """Susun isi file ASS: judul di atas, subtitle di bawah."""
    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {LEBAR}\n"
        f"PlayResY: {TINGGI}\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, "
        "Bold, Alignment, MarginL, MarginR, MarginV, Outline, Shadow\n"
        "Style: Judul,DejaVu Sans,64,&H00FFFFFF,&H00000000,-1,8,60,60,120,3,1\n"
        "Style: Sub,DejaVu Sans,54,&H00FFFFFF,&H00000000,-1,2,60,60,220,3,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Text\n"
    )
    total = sum(durasi)
    events = [f"Dialogue: 0,{_waktu_ass(0)},{_waktu_ass(total)},Judul,{judul}"]
    mulai = 0.0
    for teks, d in zip(baris, durasi):
        events.append(
            f"Dialogue: 0,{_waktu_ass(mulai)},{_waktu_ass(mulai + d)},Sub,{teks}"
        )
        mulai += d
    return header + "\n".join(events) + "\n"


def _jalankan(cmd: list[str]) -> None:
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    if hasil.returncode != 0:
        raise RuntimeError(f"ffmpeg gagal: {hasil.stderr[-800:]}")


def render(
    judul: str,
    baris: list[str],
    durasi: list[float],
    out_path: str,
    audio_path: str | None = None,
    ass_path: str = "klip.ass",
    background_path: str | None = None,
) -> str:
    """Render MP4 vertikal. Kembalikan out_path.

    Bila background_path diisi, video itu dipakai sebagai latar
    (di-loop, di-scale dan di-crop ke 1080x1920).
    """
    total = sum(durasi)
    with open(ass_path, "w", encoding="utf-8") as fh:
        fh.write(buat_ass(judul, baris, durasi))

    if background_path:
        cmd = ["ffmpeg", "-y", "-stream_loop", "-1", "-i", background_path]
        if audio_path:
            cmd += ["-i", audio_path]
        else:
            cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        cmd += [
            "-vf",
            f"scale={LEBAR}:{TINGGI}:force_original_aspect_ratio=increase,"
            f"crop={LEBAR}:{TINGGI},ass={ass_path}",
            "-t", f"{total:.2f}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest",
            out_path,
        ]
        _jalankan(cmd)
        return out_path

    latar_gradien = (
        f"gradients=s={LEBAR}x{TINGGI}:c0=0x0f2027:c1=0x203a43:"
        f"c2=0x2c5364:c3=0x0f2027:d={total:.2f}:r=30"
    )
    latar_polos = f"color=c=0x14202b:s={LEBAR}x{TINGGI}:d={total:.2f}:r=30"

    for latar in (latar_gradien, latar_polos):
        cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i", latar]
        if audio_path:
            cmd += ["-i", audio_path]
        else:
            cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        cmd += [
            "-vf", f"ass={ass_path}",
            "-t", f"{total:.2f}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest",
            out_path,
        ]
        try:
            _jalankan(cmd)
            return out_path
        except RuntimeError:
            if latar == latar_polos:
                raise
    return out_path
