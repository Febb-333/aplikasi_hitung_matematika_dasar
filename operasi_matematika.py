import streamlit as st

# --- BAGIAN 1: Definisi Fungsi Perhitungan [cite: 196-205] ---

# Fungsi Hitung Luas
def luas_segitiga(a, t):
    return (a * t) / 2

def luas_persegi_panjang(p, l):
    return p * l

def luas_jajar_genjang(a, t):
    return a * t

# Fungsi Hitung Keliling
def keliling_segitiga(a, b, c):
    return a + b + c

def keliling_persegi_panjang(p, l):
    return 2 * (p + l)

def keliling_jajar_genjang(a, b):
    return 2 * (a + b)

# --- BAGIAN 2: Mapping Fungsi dan Inputan (Dictionary) [cite: 208-233] ---

hitungLuas = {
    "Luas Segitiga": {
        "Fungsi": luas_segitiga,
        "Inputan": ['Alas', 'Tinggi']
    },
    "Luas Persegi Panjang": {
        "Fungsi": luas_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Luas Jajar Genjang": {
        "Fungsi": luas_jajar_genjang,
        "Inputan": ['Alas', 'Tinggi']
    }
}

hitungKeliling = {
    "Keliling Segitiga": {
        "Fungsi": keliling_segitiga,
        "Inputan": ['Sisi A', 'Sisi B', 'Sisi C']
    },
    "Keliling Persegi Panjang": {
        "Fungsi": keliling_persegi_panjang,
        "Inputan": ['Panjang', 'Lebar']
    },
    "Keliling Jajar Genjang": {
        "Fungsi": keliling_jajar_genjang,
        "Inputan": ['Sisi A', 'Sisi B']
    }
}

# --- BAGIAN 3: Logika Pemilihan Rumus [cite: 243-251] ---
def pilih_rumus(option):
    if option == 'Hitung Luas':
        return hitungLuas
    else:
        return hitungKeliling

# --- BAGIAN 4: Tampilan Utama (UI) Streamlit ---

# 1. Judul Aplikasi [cite: 235]
st.title("Aplikasi Hitung Bangun Datar")

# 2. Selectbox untuk memilih jenis operasi (Luas/Keliling) [cite: 236-238]
opt = st.selectbox(
    label="Pilih operasi perhitungan",
    options=['Hitung Luas', 'Hitung Keliling']
)

# 3. Mengambil dictionary rumus yang sesuai pilihan [cite: 260]
all_rumus = pilih_rumus(opt)

# 4. Radio Button untuk memilih Bangun Datar [cite: 261-265]
pilih_hitung = st.radio(
    label="Pilih Hitung",
    options=all_rumus.keys(),
    horizontal=True
)

# 5. Membuat Input Form secara Dinamis [cite: 273]
# Loop membuat input angka berdasarkan list "Inputan" di dictionary
inputs = []
for label in all_rumus[pilih_hitung]["Inputan"]:
    nilai = st.number_input(label, value=0.0)
    inputs.append(nilai)

# 6. Tombol Hitung dan Menampilkan Hasil [cite: 286-288]
if st.button('Hitung'):
    # Memanggil fungsi matematika menggunakan argument unpacking (*)
    hasil = all_rumus[pilih_hitung]["Fungsi"](*inputs)
    
    # Menampilkan hasil dengan styling HTML Markdown
    st.markdown(f'<h2 style="color:green; text-align:center;">Hasil: {hasil}</h2>', unsafe_allow_html=True)
