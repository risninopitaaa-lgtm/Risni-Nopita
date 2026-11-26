import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kalkulator Laundry Gen Z Rissniiiie", page_icon="🧺")

# Kumpulan Harga
HARGA_LAYANAN = {
    "Cuci + Kering": 5000,
    "Cuci + Setrika": 7000,
    "Setrika Saja": 4000,
}
TAMBAHAN_KECEPATAN = {
    "Reguler (3 hari)": 0,
    "Express (1 hari)": 2000,
    "Kilat (6 jam)": 4000,
}
ONGKOS_PER_KM = 2000


# -- Fungsi buatan sendiri --
def hitung_total(berat, harga_kg, tambahan_kg, jarak_km, is_member):
    """Mengembalikan subtotal, persen diskon, nominal diskon, ongkir, dan total bayar."""
    subtotal = berat * (harga_kg + tambahan_kg)

    # Logika diskon (if / elif / else)
    if berat >= 10:
        persen = 15
    elif berat >= 5:
        persen = 10
    elif berat >= 3:
        persen = 5
    else:
        persen = 0

    # Bonus diskon pelanggan setia ehehe
    if is_member:
        persen += 5

    diskon = subtotal * persen / 100

    # Gratis ongkir jika subtotalnya besar
    if subtotal >= 75000:
        ongkir = 0
    else:
        ongkir = jarak_km * ONGKOS_PER_KM

    total = subtotal - diskon + ongkir
    return subtotal, persen, diskon, ongkir, total


def rupiah(angka):
    return "Rp {:,.0f}".format(angka).replace(",", ".")


# Tema
st.title("🧺 Laundry Gen Z")
st.caption("Hitung biaya laundry + diskon otomatis.")

col1, col2 = st.columns(2)

with col1:
    berat = st.number_input("Berat cucian (kg)", min_value=0.5, max_value=100.0, value=3.0, step=0.5)
    layanan = st.selectbox("Jenis layanan", list(HARGA_LAYANAN.keys()))
    kecepatan = st.radio("Kecepatan", list(TAMBAHAN_KECEPATAN.keys()))

with col2:
    jarak = st.slider("Jarak antar-jemput (km)", 0, 10, 2)
    member = st.checkbox("Pelanggan setia laundry (diskon tambahan 5%)")

st.divider()

# Kalkulator
subtotal, persen, diskon, ongkir, total = hitung_total(
    berat,
    HARGA_LAYANAN[layanan],
    TAMBAHAN_KECEPATAN[kecepatan],
    jarak,
    member,
)

# Hasilnya
m1, m2, m3 = st.columns(3)
m1.metric("Subtotal", rupiah(subtotal))
m2.metric("Diskon", f"{persen}%", delta=f"-{rupiah(diskon)}", delta_color="inverse")
m3.metric("Total Bayar", rupiah(total))

if persen > 0:
    st.success(f"Asyekkkk Kamu hemat {rupiah(diskon)}! 🎉")
else:
    st.info("Cuci minimal 3 kg untuk mendapat diskon.")

if ongkir == 0 and jarak > 0:
    st.success("Gratis ongkir karena subtotal ≥ Rp 75.000 🚚")

st.subheader("Rincian Biaya")
rincian = pd.DataFrame(
    {"Biaya": [subtotal, -diskon, ongkir]},
    index=["Subtotal", "Diskon", "Ongkir"],
)
st.bar_chart(rincian)