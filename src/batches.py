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
    "oktnov-2026": dict(
        id="oktnov-2026",
        label="Oktober–November 2026",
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
URUTAN = ["oktnov-2026", "agustus-2026"]
DEFAULT = "oktnov-2026"


def get(batch_id: str | None) -> dict:
    """Metadata batch; fallback ke DEFAULT bila id tak dikenal."""
    return BATCHES.get(batch_id or "") or BATCHES[DEFAULT]


def pilihan() -> list[tuple[str, str]]:
    """[(id, label), ...] untuk selectbox, sesuai URUTAN."""
    return [(bid, BATCHES[bid]["label"]) for bid in URUTAN if bid in BATCHES]
