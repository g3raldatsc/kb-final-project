import sys
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import streamlit as st

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from src.ramalan import PaketModel  # noqa: E402

st.set_page_config(page_title="Peramalan Harga Cabai Rawit Merah", layout="wide")

BERKAS_PAKET = RAIZ / "Model" / "paket_model_web.json"
BERKAS_DATA = RAIZ / "Dataset" / "Clean" / "harga_cabai_rawit_merah_bersih.csv"
sumbu_rupiah = FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", "."))

def rupiah(nilai):
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")

@st.cache_resource
def muat_model():
    return PaketModel.muat(BERKAS_PAKET)

@st.cache_data
def muat_riwayat():
    df = pd.read_csv(BERKAS_DATA, parse_dates=["tanggal"])
    return df.set_index("tanggal")["harga"].sort_index()

if not BERKAS_PAKET.exists() or not BERKAS_DATA.exists():
    st.error("Berkas model atau data tidak ditemukan. Jalankan Notebook 3 sampai 7 terlebih dahulu.")
    st.stop()

model = muat_model()
riwayat = muat_riwayat()
evaluasi = model.data["evaluasi_uji"]
mape_ga = evaluasi["ga_fts"]["MAPE_%"]
mape_naive = evaluasi["naive"]["MAPE_%"]

st.title("Peramalan Harga Cabai Rawit Merah Jawa Timur")
st.caption("Fuzzy Time Series dengan batas interval yang dioptimasi Algoritma Genetika. "
           "Proyek Akhir Kecerdasan Buatan.")

tab_ramal, tab_riwayat, tab_aturan, tab_banding, tab_tentang = st.tabs(
    ["Prediksi", "Riwayat dan Ramalan", "Aturan Fuzzy", "Perbandingan Model", "Tentang"])

# Prediksi
with tab_ramal:
    st.subheader("Prediksi harga pencatatan berikutnya")
    st.write("Masukkan harga pencatatan terakhir. Secara bawaan terisi dengan data terakhir pada riwayat.")
    kolom_masukan = st.columns(2)
    tanggal_terakhir = kolom_masukan[0].date_input(
        "Tanggal pencatatan terakhir", value=riwayat.index[-1].date())
    harga_terakhir = kolom_masukan[1].number_input(
        "Harga pencatatan terakhir (Rp/kg)", min_value=1000, max_value=300000,
                value=int(riwayat.iloc[-1]), step=250)
    st.caption(
        f"Riwayat data pada aplikasi berakhir pada {riwayat.index[-1].date()}. Prediksi selalu untuk hari kerja "
        f"setelah tanggal yang dimasukkan. Untuk meramalkan hari yang lebih baru, masukkan tanggal dan harga terbaru.")

    try:
        hasil = model.ramal_berikutnya(harga_terakhir, tanggal_terakhir)
    except ValueError as galat:
        st.error(str(galat))
        st.stop()

    kolom_hasil = st.columns(3)
    kolom_hasil[0].metric("Harga terakhir", rupiah(hasil["harga_terakhir"]))
    kolom_hasil[1].metric(
        f"Prediksi {hasil['hari_berikutnya']}, {hasil['tanggal_berikutnya']}",
        rupiah(hasil["titik_ramal"]),
        delta=f"{hasil['perubahan_persen']:+.1f}% dari harga terakhir", delta_color="off")
    kolom_hasil[2].metric("Pembanding naive (harga terakhir diulang)", rupiah(hasil["ramalan_naive"]))

    st.markdown(
        f"**Cara model sampai pada angka ini.** Harga terakhir berada pada himpunan fuzzy "
        f"**{hasil['nama_himpunan']}** ({rupiah(hasil['batas_bawah'])} sampai {rupiah(hasil['batas_atas'])}). "
        f"Dalam data pelatihan, setelah himpunan ini harga berikutnya pernah berada pada himpunan "
        f"{', '.join(hasil['tujuan'])}. Prediksi adalah rata-rata titik tengah himpunan-himpunan tersebut.")

    if hasil["di_luar_semesta"]:
        st.warning("Harga yang dimasukkan berada di luar rentang harga yang dikenal model, sehingga "
                   "dipetakan ke himpunan terdekat. Prediksi kurang dapat diandalkan.")

    mape_per_hari = evaluasi["mape_per_hari"]
    mape_hari = mape_per_hari.get(hasil["hari_berikutnya"], {}).get("ga_fts", mape_ga)
    bawah = hasil["titik_ramal"] * (1 - mape_hari / 100)
    atas = hasil["titik_ramal"] * (1 + mape_hari / 100)
    st.info(
        f"Perkiraan rentang kesalahan tipikal untuk hari {hasil['hari_berikutnya']}: "
        f"{rupiah(bawah)} sampai {rupiah(atas)}. Rentang ini berasal dari MAPE pengujian "
        f"({mape_hari:.1f}%), bukan interval kepercayaan statistik.")

    if hasil["hari_berikutnya"] == "Senin":
        lain = [v["ga_fts"] for h, v in mape_per_hari.items() if h != "Senin"]
        st.warning(
            f"Hari berikutnya adalah Senin. Pada pengujian, hari Senin paling sulit diramalkan: "
            f"MAPE {mape_per_hari['Senin']['ga_fts']:.1f}% dibanding rata-rata {sum(lain) / len(lain):.1f}% "
            f"pada Selasa sampai Jumat.")

    st.caption(
        f"Catatan jujur: pada data uji, model naive (mengulang harga terakhir) memiliki MAPE "
        f"{mape_naive:.2f}%, lebih kecil daripada GA-FTS ({mape_ga:.2f}%). Kelebihan GA-FTS adalah aturan "
        f"yang dapat dibaca dan dijelaskan, bukan akurasi yang lebih tinggi daripada model sederhana. "
        f"Hari libur nasional tidak dikenali, sehingga tanggal berikutnya hanyalah hari kerja berikutnya.")

# Riwayat
with tab_riwayat:
    st.subheader("Riwayat harga dan ramalan satu langkah")
    jumlah_hari = st.slider("Jumlah hari terakhir yang ditampilkan", min_value=60,
                            max_value=len(riwayat), value=250, step=10)
    tampil_batas = st.checkbox("Tampilkan batas interval fuzzy", value=False)

    ramalan = pd.Series(model.ramal(riwayat.values[:-1]), index=riwayat.index[1:])
    awal = riwayat.index[-jumlah_hari]
    aktual_tampil, ramalan_tampil = riwayat.loc[awal:], ramalan.loc[awal:]
    mape_tampil = ((aktual_tampil.loc[ramalan_tampil.index] - ramalan_tampil).abs()
                   / aktual_tampil.loc[ramalan_tampil.index]).mean() * 100

    gambar, sumbu = plt.subplots(figsize=(11, 4.5))
    sumbu.plot(aktual_tampil.index, aktual_tampil.values, color="black", linewidth=1.3, label="Harga aktual")
    sumbu.plot(ramalan_tampil.index, ramalan_tampil.values, color="tab:red", linewidth=0.9,
               label="Ramalan satu langkah GA-FTS")
    if tampil_batas:
        for b in model.batas:
            sumbu.axhline(b, color="gray", linewidth=0.4, linestyle="--")
    awal_uji = pd.Timestamp(evaluasi["periode"][0])
    if aktual_tampil.index.min() < awal_uji:
        sumbu.axvline(awal_uji, color="tab:blue", linestyle=":", label="Awal periode uji")
    sumbu.set_ylabel("Harga (Rp/kg)")
    sumbu.yaxis.set_major_formatter(sumbu_rupiah)
    sumbu.grid(alpha=0.3)
    sumbu.legend()
    st.pyplot(gambar)
    st.caption(
        f"MAPE pada jendela yang ditampilkan: {mape_tampil:.2f}%. Sebelum awal periode uji "
        f"({evaluasi['periode'][0]}), data yang tampil sama dengan data yang dipakai untuk melatih model, "
        f"sehingga bukan ukuran kinerja yang jujur. Ukuran yang jujur ada pada tab Perbandingan Model.")

# Aturan
with tab_aturan:
    st.subheader("Himpunan fuzzy dan aturan hasil optimasi")
    st.write(f"Model memakai {model.k} himpunan fuzzy. Batas interval dicari oleh Algoritma Genetika "
             f"pada data {model.data['dilatih_pada'][0]} sampai {model.data['dilatih_pada'][1]}.")
    tabel = model.tabel_aturan()
    tabel_tampil = tabel.copy()
    for kolom in ("batas_bawah", "batas_atas", "titik_ramal"):
        tabel_tampil[kolom] = tabel_tampil[kolom].round(0).astype(int)
    st.dataframe(tabel_tampil)
    st.write("Jumlah data pelatihan pada tiap himpunan:")
    gambar_data, sumbu_data = plt.subplots(figsize=(11, 3.5))
    sumbu_data.bar(list(tabel.index), tabel["jumlah_data"].values, color="tab:blue")
    sumbu_data.set_ylabel("Jumlah hari")
    sumbu_data.grid(axis="y", alpha=0.3)
    st.pyplot(gambar_data)
    st.caption("Himpunan pada harga tertinggi memiliki data pelatihan yang sedikit, sehingga aturannya "
               "kurang kuat dibanding himpunan pada harga menengah.")

# Perbandingan
with tab_banding:
    st.subheader("Kinerja seluruh model pada data uji")
    st.write(f"Periode uji: {evaluasi['periode'][0]} sampai {evaluasi['periode'][1]} "
             f"({evaluasi['jumlah_hari']} hari). Seluruh model dilatih tanpa melihat periode ini.")
    banding = pd.DataFrame(evaluasi["perbandingan"]).set_index("model").sort_values("MAPE_%")
    st.dataframe(banding.round(2))
    urut_mape = banding["MAPE_%"].sort_values(ascending=False)
    warna = ["tab:blue" if n == "Naive" else "tab:red" if n.startswith("GA-FTS")
             else "lightcoral" if n.startswith("FTS") else "tab:gray" for n in urut_mape.index]
    gambar_banding, sumbu_banding = plt.subplots(figsize=(10, 6))
    sumbu_banding.barh(list(urut_mape.index), urut_mape.values, color=warna)
    sumbu_banding.axvline(mape_naive, color="black", linestyle="--", linewidth=1)
    sumbu_banding.set_xlabel("MAPE pada data uji (%), garis putus: naive")
    sumbu_banding.grid(axis="x", alpha=0.3)
    st.pyplot(gambar_banding)
    st.write("MAPE tiap hari pencatatan (data uji):")
    st.dataframe(pd.DataFrame(evaluasi["mape_per_hari"]).T.rename(
        columns={"ga_fts": "GA-FTS", "naive": "Naive"}).round(2))
    st.caption("Semakin kecil MAPE, semakin akurat. Fuzzy Time Series hasil optimasi lebih baik daripada "
               "Fuzzy Time Series berinterval sama panjang dan berfrekuensi sama, tetapi masih lebih buruk "
               "daripada naive, ARIMA, dan regresi linear.")

# Tentang
with tab_tentang:
    st.subheader("Tentang aplikasi")
    st.markdown(f"""
**Data.** Harga harian cabai rawit merah di pasar tradisional Provinsi Jawa Timur dari Pusat Informasi
Harga Pangan Strategis (PIHPS) Nasional, Bank Indonesia. Hari tanpa data dihapus dan satu anomali
(21 Agustus 2020) dikeluarkan.

**Metode.** Fuzzy Time Series model Chen orde satu. Semesta harga dibagi menjadi {model.k} interval
dengan batas yang dicari Algoritma Genetika (minimal selebar 25% dari pembagian sama panjang, fitness MAPE
pada data pelatihan). Peramalan bersifat satu langkah: harga pencatatan berikutnya dari harga pencatatan
terakhir.

**Evaluasi.** Data dibagi berurutan waktu menjadi latih, validasi, dan uji. Model akhir dilatih pada latih
dan validasi, lalu diuji sekali pada data uji. MAPE uji GA-FTS {mape_ga:.2f}%, naive {mape_naive:.2f}%.

**Keterbatasan.**
1. Evaluasi memakai satu periode uji.
2. Model hanya memakai riwayat harga, tanpa cuaca, musim, atau hari raya.
3. Model naive, ARIMA, dan regresi linear lebih akurat pada data uji.
4. Hari Senin lebih sulit diramalkan.
5. Hari libur nasional tidak dikenali.

Aplikasi ini adalah proyek akademik dan bukan saran perdagangan atau investasi.
""")