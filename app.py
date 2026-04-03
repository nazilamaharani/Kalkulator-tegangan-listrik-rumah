import streamlit as st

# Judul
st.title("⚡ Kalkulator Listrik Rumah")
st.write("Hitung konsumsi listrik dan biaya peralatan rumah tangga")

# Tarif listrik
tarif = st.number_input("Masukkan Tarif Listrik (Rp/kWh)", value=1500)

st.write("---")

# Input jumlah alat
jumlah_alat = st.number_input("Jumlah alat listrik", min_value=1, step=1)

total_energi = 0

# Loop input alat
for i in range(int(jumlah_alat)):
    st.subheader(f"Alat ke-{i+1}")
    
    nama = st.text_input(f"Nama alat {i+1}", key=f"nama{i}")
    daya = st.number_input(f"Daya (Watt) {i+1}", key=f"daya{i}")
    jam = st.number_input(f"Lama pemakaian (jam/hari) {i+1}", key=f"jam{i}")
    hari = st.number_input(f"Jumlah hari {i+1}", key=f"hari{i}")

    energi = (daya / 1000) * jam * hari
    total_energi += energi

    st.write(f"Energi {nama}: {energi:.2f} kWh")
    st.write("---")

# Total energi & biaya
total_biaya = total_energi * tarif

st.subheader("📊 Total Pemakaian")
st.write(f"Total Energi: {total_energi:.2f} kWh")
st.write(f"Total Biaya: Rp {total_biaya:,.0f}")

# Tips hemat listrik
st.write("---")
st.subheader("💡 Tips Hemat Listrik")

if total_energi > 100:
    st.warning("Pemakaian listrik tinggi! Coba kurangi penggunaan alat berdaya besar.")
else:
    st.success("Pemakaian listrik masih tergolong hemat 👍")
