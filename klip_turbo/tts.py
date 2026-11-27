"""Text-to-speech opsional memakai edge-tts.

Kalau edge-tts tidak terpasang atau jaringan gagal, fungsi mengembalikan
None dan render lanjut tanpa suara (subtitle tetap dibakar ke video).
"""

from __future__ import annotations

import asyncio
import os


async def _sintesis(teks: str, voice: str, out_path: str) -> None:
    import edge_tts  # impor lokal: dependensi opsional

    communicate = edge_tts.Communicate(teks, voice)
    await communicate.save(out_path)


def buat_suara(teks: str, out_path: str, voice: str = "id-ID-ArdiNeural") -> str | None:
    """Sintesis suara ke out_path. Kembalikan path bila berhasil, None bila tidak."""
    try:
        asyncio.run(_sintesis(teks, voice, out_path))
    except Exception:
        return None
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        return out_path
    return None
