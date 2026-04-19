import streamlit as st

st.title("APLIKASI DAILY REPORT")

# =========================
# Input Tanggal
# =========================
tanggal = st.date_input("Masukkan tanggal")

# =========================
# Input Tunai
# =========================
st.subheader("Tunai")

tunai_awal = st.number_input("Tunai awal", min_value=0, step=1000)

jumlah_tambahan_tunai = st.number_input(
    "Berapa tambahan tunai?", min_value=0, step=1
)

tambahan_tunai = []
for i in range(int(jumlah_tambahan_tunai)):
    nominal = st.number_input(f"Tambahan tunai ke-{i+1}", min_value=0, step=1000)
    tambahan_tunai.append(nominal)

# =========================
# Input Non Tunai
# =========================
st.subheader("Non Tunai")

non_tunai_awal = st.number_input("Non tunai awal", min_value=0, step=1000)

jumlah_tambahan_non = st.number_input(
    "Berapa tambahan non tunai?", min_value=0, step=1
)

tambahan_non_tunai = []
for i in range(int(jumlah_tambahan_non)):
    nominal = st.number_input(f"Tambahan non tunai ke-{i+1}", min_value=0, step=1000)
    tambahan_non_tunai.append(nominal)

# =========================
# Input Pengeluaran
# =========================
st.subheader("Pengeluaran")

jumlah_pengeluaran = st.number_input(
    "Berapa jenis pengeluaran?", min_value=0, step=1
)

daftar_pengeluaran = []
total_pengeluaran = 0

for i in range(int(jumlah_pengeluaran)):
    nama = st.text_input(f"Nama pengeluaran ke-{i+1}")
    nominal = st.number_input(f"Nominal ke-{i+1}", min_value=0, step=1000)

    daftar_pengeluaran.append((nama, nominal))
    total_pengeluaran += nominal

# =========================
# Duit Kopi Legend 😄
# =========================
duit_kopi_legend = st.number_input("Duit Kopi Legend", min_value=0, step=1000)

# =========================
# Tombol Hitung
# =========================
if st.button("Hitung"):

    total_tunai = tunai_awal + sum(tambahan_tunai)
    total_non_tunai = non_tunai_awal + sum(tambahan_non_tunai)
    jumlah_keseluruhan = total_tunai + total_non_tunai

    hasil_bersih = total_tunai - total_pengeluaran - duit_kopi_legend

    # Anti minus
    total_tunai = max(total_tunai, 0)
    total_non_tunai = max(total_non_tunai, 0)
    jumlah_keseluruhan = max(jumlah_keseluruhan, 0)
    hasil_bersih = max(hasil_bersih, 0)

    # =========================
    # Output
    # =========================
    st.header("DAILY REPORT")

    st.write(f"Tanggal: {tanggal}")

    st.subheader("Tunai")
    st.write(f"Total: Rp{total_tunai:,.0f}".replace(",", "."))

    st.subheader("Non Tunai")
    st.write(f"Total: Rp{total_non_tunai:,.0f}".replace(",", "."))

    st.subheader("Jumlah Keseluruhan")
    st.write(f"Rp{jumlah_keseluruhan:,.0f}".replace(",", "."))

    st.subheader("Pengeluaran")
    for nama, nominal in daftar_pengeluaran:
        st.write(f"- {nama} : Rp{nominal:,.0f}".replace(",", "."))

    st.write(f"Total Pengeluaran: Rp{total_pengeluaran:,.0f}".replace(",", "."))

    st.write(f"Duit Kopi Legend: Rp{duit_kopi_legend:,.0f}".replace(",", "."))

    st.subheader("Hasil Bersih")
    st.write(f"Rp{hasil_bersih:,.0f}".replace(",", "."))