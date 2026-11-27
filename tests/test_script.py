from klip_turbo.script import buat_naskah, estimasi_durasi


def test_naskah_mengandung_topik():
    baris = buat_naskah("planet hujan besi")
    assert len(baris) >= 5
    assert any("planet hujan besi" in b for b in baris)


def test_durasi_positif():
    durasi = estimasi_durasi(["satu dua tiga", "pendek"])
    assert all(d >= 1.6 for d in durasi)
