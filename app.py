import streamlit as st
from datetime import datetime

# Konfigurasi Halaman
st.set_page_config(page_title="Asisten Tani Paruh Waktu", page_icon="🌶️", layout="centered")

st.title("🌶️ Asisten Tani Paruh Waktu")
st.write("Sistem Monitoring Uji Coba 60 Pohon Cabai Anda")
st.markdown("---")

# 1. PENGATURAN UMUR TANAMAN
st.sidebar.header("⚙️ Pengaturan Kebun")
tgl_tanam = st.sidebar.date_input("Tanggal Pindah Tanam:", datetime(2026, 6, 1))
hari_ini = datetime.now().date()
selisih_hari = (hari_ini - tgl_tanam).days
mst = max(0, selisih_hari // 7)

# Tampilan Status di Utama
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Umur Tanaman (Hari)", value=f"{selisih_hari} Hari")
with col2:
    st.metric(label="Fase Tanaman", value=f"{mst} MST")

# Tentukan Fase Berdasarkan MST
if mst <= 3:
    fase = "Vegetatif Awal"
    resep = "1 sdm NPK 16-16-16 dilarutkan dalam 5 Liter air. Kocor 200ml/polybag."
elif mst <= 5:
    fase = "Vegetatif Akhir"
    resep = "2 sdm NPK 16-16-16 dilarutkan dalam 5 Liter air. Kocor 250ml/polybag."
elif mst <= 8:
    fase = "Generatif (Bunga)"
    resep = "2 sdm NPK + 1 sdm MKP dilarutkan dalam 5 Liter air. Kocor 300ml/polybag."
else:
    fase = "Pematangan Buah"
    resep = "2 sdm NPK + 1 sdm KNO3 Putih dilarutkan dalam 5 Liter air. Kocor 400ml/polybag."

st.info(f"**Status Saat Ini:** Tanaman Anda berada di **Fase {fase}**. \n\n**Rekomendasi Nutrisi:** {resep}")

st.markdown("---")

# 2. CHECKLIST JADWAL SESUAI WAKTU KERJA ANDA
st.subheader("📅 Checklist Tugas Hari Ini")

# Ambil jam sekarang
jam_sekarang = datetime.now().hour

if 6 <= jam_sekarang < 8:
    st.warning("🌅 **Sesi Pagi (06.00 - 08.00) - Waktunya Cek Kebun!**")
    st.checkbox("Siram kilat 60 polybag/karung (Media harus lembab).")
    st.checkbox("Intip balik daun cabai secara acak (Cari kutu/ulat sebelum berangkat kerja).")
elif 8 <= jam_sekarang < 16:
    st.success("💼 **Sesi Kerja (08.00 - 16.30) - Anda Aman Bekerja.**")
    st.write("Tanaman sedang berjemur matahari. Sistem manual aman ditinggal jika sudah disiram pagi tadi.")
else:
    st.error("🌇 **Sesi Sore/Malam (16.30 - Malam) - Waktu Perawatan**")
    st.checkbox("Cek kelembaban tanah sepulang kerja (Apakah layu?).")
    st.checkbox("Wiwil / potong tunas air di bawah cabang Y (Jika ada).")
    st.checkbox("Jadwal Pemupukan Kocor Mingguan (Gunakan Kalkulator di bawah).")

st.markdown("---")

# 3. KALKULATOR KOCOR DIGITAL
st.subheader("🧮 Kalkulator Dosis Kocor Efisien")
jumlah_pohon = st.number_input("Masukkan jumlah pohon yang disiram:", value=60)

if st.button("Hitung Kebutuhan Pupuk & Air"):
    # Rumus pendekatan dosis berdasarkan fase
    if fase == "Vegetatif Awal":
        air_total = (jumlah_pohon * 200) / 1000  # Liter
    elif fase == "Vegetatif Akhir":
        air_total = (jumlah_pohon * 250) / 1000
    elif fase == "Generatif (Bunga)":
        air_total = (jumlah_pohon * 300) / 1000
    else:
        air_total = (jumlah_pohon * 400) / 1000
        
    # Standar 1 sdm per 5 liter air
    npk_butuh = (air_total / 5) * 15 # gram
    
    st.success(f"**Hasil Analisis untuk {jumlah_pohon} Pohon:**")
    st.write(f"💧 Air Bersih yang Harus Disiapkan: **{air_total:.1f} Liter**")
    st.write(f"🧪 Estimasi Pupuk NPK yang Dilarutkan: **{npk_butuh:.1f} gram** (Sekitar **{npk_butuh/15:.1f} Sendok Makan**)")

st.markdown("---")
st.caption("Aplikasi Pelacak Cabai v1.0 • Didesain khusus untuk pekerja paruh waktu.")
