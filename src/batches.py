"""Daftar batch tagihan Filia yang bisa dipilih di dashboard.

Tiap batch = satu periode penagihan dengan kumpulan lampiran (JSON hasil baca)
sendiri. Keputusan finance disimpan terpisah per batch (pakai `id`), jadi
batch lama tetap utuh saat batch baru ditambahkan.

Menambah batch baru: cukup tambahkan satu entri di sini + taruh folder JSON-nya
di data/batches/<nama>/lampiran/.
"""
from __future__ import annotations

import datetime as dt

from src import config

# id -> metadata batch
BATCHES: dict[str, dict] = {
    "november-2026": dict(
        id="november-2026",
        label="Claim rafraksi 12",
        periode="November 2026",
        # bulan tagih (acuan aturan "klaim > 12 bulan")
        ref_date=dt.date(2026, 11, 30),
        lampiran_dir=config.BATCHES_DIR / "2026-november" / "lampiran",
    ),
    "oktnov-2026": dict(
        id="oktnov-2026",
        label="Claim rafraksi 11",
        periode="Okt–Nov 2026",
        # bulan tagih (acuan aturan "klaim > 12 bulan")
        ref_date=dt.date(2026, 11, 30),
        lampiran_dir=config.BATCHES_DIR / "2026-oktnov" / "lampiran",
    ),
    "agustus-2026": dict(
        id="agustus-2026",
        label="Agustus 2026",
        periode="Agustus 2026",
        ref_date=dt.date(2026, 10, 28),
        # batch acuan: pakai hasil baca contoh yang sudah diverifikasi
        lampiran_dir=config.CONTOH_LAMPIRAN_DIR,
    ),
}

# urutan tampil di dropdown (batch terbaru di atas)
URUTAN = ["november-2026", "oktnov-2026", "agustus-2026"]
DEFAULT = "november-2026"


def get(batch_id: str | None) -> dict:
    """Metadata batch; fallback ke DEFAULT bila id tak dikenal."""
    return BATCHES.get(batch_id or "") or BATCHES[DEFAULT]


def label(batch_id: str, nama_custom: dict[str, str] | None = None) -> str:
    """Nama tampil batch: pakai nama custom pengguna bila ada, selainnya bawaan."""
    bawaan = (BATCHES.get(batch_id) or BATCHES[DEFAULT])["label"]
    return (nama_custom or {}).get(batch_id) or bawaan


def label_bawaan(batch_id: str) -> str:
    """Label asli dari kode (sebelum diganti pengguna)."""
    return (BATCHES.get(batch_id) or BATCHES[DEFAULT])["label"]


def pilihan(nama_custom: dict[str, str] | None = None) -> list[tuple[str, str]]:
    """[(id, label), ...] untuk selectbox, sesuai URUTAN.

    ``nama_custom`` (opsional) = {batch_id: nama} dari :mod:`src.nama_batch`
    untuk menimpa label bawaan dengan nama pilihan pengguna.
    """
    ov = nama_custom or {}
    return [(bid, ov.get(bid) or BATCHES[bid]["label"])
            for bid in URUTAN if bid in BATCHES]
