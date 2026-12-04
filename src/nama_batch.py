"""Nama tampil batch yang bisa diganti pengguna dari dashboard.

Menyimpan pemetaan {batch_id: nama_custom} secara PERMANEN, memakai
infrastruktur yang sudah ada (tanpa perlu bikin tabel Supabase baru):

- Online (Supabase dikonfigurasi): file ``config/nama_batch.json`` di Supabase
  Storage (bucket ``uploads``), lewat modul :mod:`src.penyimpanan`.
- Lokal (tanpa Supabase): file ``output/nama_batch.json``.

Label bawaan tetap didefinisikan di :mod:`src.batches`. Modul ini HANYA
menimpa nama tampil bila pengguna sudah menggantinya. Bila penyimpanan kosong
atau gagal dibaca, dashboard otomatis memakai label bawaan (tidak pernah error).
"""
from __future__ import annotations

import json

from src import config, penyimpanan

_PREFIX = "config"
_NAMA = "nama_batch.json"
_LOKAL = config.OUTPUT_DIR / _NAMA


def _bersih(raw) -> dict[str, str]:
    """Pastikan hasil berupa {str: str} dan buang entri kosong."""
    if not isinstance(raw, dict):
        return {}
    out: dict[str, str] = {}
    for k, v in raw.items():
        nama = str(v).strip()
        if nama:
            out[str(k)] = nama
    return out


def muat() -> dict[str, str]:
    """{batch_id: nama_custom}. Kosong bila belum ada / gagal dibaca.

    Tidak pernah melempar error -> pemanggil aman memakai label bawaan.
    """
    # Online -> Supabase Storage
    if penyimpanan.aktif():
        try:
            data = penyimpanan.unduh(_PREFIX, _NAMA)
            return _bersih(json.loads(data)) if data else {}
        except Exception:
            return {}
    # Lokal
    try:
        if _LOKAL.exists():
            return _bersih(json.loads(_LOKAL.read_text(encoding="utf-8")))
    except Exception:
        pass
    return {}


def simpan(batch_id: str, nama: str) -> None:
    """Simpan nama custom untuk satu batch (menimpa yang lama).

    ``nama`` kosong -> hapus override, batch kembali ke label bawaan.
    """
    data = muat()
    nama = (nama or "").strip()
    if nama:
        data[batch_id] = nama
    else:
        data.pop(batch_id, None)
    blob = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
    if penyimpanan.aktif():
        penyimpanan.unggah(_PREFIX, _NAMA, blob, "application/json")
        return
    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    _LOKAL.write_bytes(blob)
