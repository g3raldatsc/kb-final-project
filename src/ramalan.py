import json
from datetime import timedelta

import numpy as np
import pandas as pd

from src.fts import fuzzifikasi

NAMA_HARI = {0: "Senin", 1: "Selasa", 2: "Rabu", 3: "Kamis", 4: "Jumat", 5: "Sabtu", 6: "Minggu"}

def hari_kerja_berikutnya(tanggal):
    """Hari kerja (Senin sampai Jumat) berikutnya setelah tanggal. Hari libur nasional tidak diketahui."""
    berikut = pd.Timestamp(tanggal).date() + timedelta(days=1)
    while berikut.weekday() >= 5:
        berikut += timedelta(days=1)
    return berikut


class PaketModel:
    """Model GA-FTS yang sudah dikemas (batas interval dan aturan) untuk dipakai aplikasi."""
    def __init__(self, data):
        self.data = data
        self.batas = np.asarray(data["batas"], dtype=float)
        self.k = len(self.batas) - 1
        self.titik_tengah = (self.batas[:-1] + self.batas[1:]) / 2
        self.titik_ramal = np.asarray(data["titik_ramal"], dtype=float)
        self.flrg = {int(i): list(v) for i, v in data["flrg"].items()}
        self.jumlah_data = np.asarray(data["jumlah_data"], dtype=int)
        self.jumlah_transisi = np.asarray(data["jumlah_transisi"], dtype=int)
        if len(self.titik_ramal) != self.k or len(self.flrg) != self.k:
            raise ValueError("Isi paket model tidak konsisten dengan jumlah interval")

    @classmethod
    def muat(cls, path):
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f))

    def ramal(self, nilai_sebelumnya):
        """Ramalan satu langkah untuk banyak nilai sekaligus (harga pencatatan sebelumnya)."""
        return self.titik_ramal[fuzzifikasi(nilai_sebelumnya, self.batas)]

    def ramal_berikutnya(self, harga_terakhir, tanggal_terakhir):
        """Ramalan harga pencatatan berikutnya beserta penjelasan aturan yang dipakai."""
        harga = float(harga_terakhir)
        if not np.isfinite(harga) or harga <= 0:
            raise ValueError("Harga harus berupa bilangan positif")
        i = int(fuzzifikasi(harga, self.batas))
        prediksi = float(self.titik_ramal[i])
        tanggal = hari_kerja_berikutnya(tanggal_terakhir)
        return {
            "harga_terakhir": harga,
            "indeks_himpunan": i,
            "nama_himpunan": f"A{i + 1}",
            "batas_bawah": float(self.batas[i]),
            "batas_atas": float(self.batas[i + 1]),
            "tujuan": [f"A{j + 1}" for j in self.flrg[i]],
            "jumlah_data_himpunan": int(self.jumlah_data[i]),
            "titik_ramal": prediksi,
            "ramalan_naive": harga,
            "perubahan_persen": (prediksi / harga - 1) * 100,
            "tanggal_berikutnya": tanggal,
            "hari_berikutnya": NAMA_HARI[tanggal.weekday()],
            "di_luar_semesta": bool(harga < self.batas[0] or harga > self.batas[-1]),
        }

    def tabel_aturan(self):
        baris = []
        for i in range(self.k):
            baris.append({
                "himpunan": f"A{i + 1}",
                "batas_bawah": self.batas[i],
                "batas_atas": self.batas[i + 1],
                "jumlah_data": int(self.jumlah_data[i]),
                "jumlah_transisi": int(self.jumlah_transisi[i]),
                "tujuan": ", ".join(f"A{j + 1}" for j in self.flrg[i]) or "(tanpa aturan)",
                "titik_ramal": self.titik_ramal[i],
            })
        return pd.DataFrame(baris).set_index("himpunan")