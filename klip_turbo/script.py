"""Pembuat naskah pendek Bahasa Indonesia dari sebuah topik.

Versi 0.1 memakai template hook yang bisa diedit bebas. Untuk naskah
sendiri, pakai opsi --script pada CLI (satu baris = satu subtitle).
"""

from __future__ import annotations


def buat_naskah(topik: str) -> list[str]:
    """Kembalikan daftar baris naskah untuk topik yang diberikan."""
    topik = topik.strip()
    if not topik:
        raise ValueError("topik tidak boleh kosong")
    return [
        f"Pernah dengar soal {topik}?",
        "Ini fakta yang jarang orang tahu.",
        f"{topik.capitalize()} ternyata menyimpan cerita menarik.",
        "Banyak orang melewatkannya begitu saja.",
        "Padahal dampaknya terasa sampai sekarang.",
        "Menurut kamu, ini kebetulan atau memang disengaja?",
    ]


def baca_naskah_file(path: str) -> list[str]:
    """Baca naskah dari file teks: satu baris non-kosong = satu subtitle."""
    with open(path, encoding="utf-8") as fh:
        baris = [ln.strip() for ln in fh if ln.strip()]
    if not baris:
        raise ValueError(f"file naskah kosong: {path}")
    return baris


def estimasi_durasi(baris: list[str], detik_per_kata: float = 0.42) -> list[float]:
    """Estimasi durasi tampil tiap baris dari jumlah kata."""
    durasi = []
    for teks in baris:
        kata = max(len(teks.split()), 1)
        durasi.append(max(1.6, kata * detik_per_kata))
    return durasi
