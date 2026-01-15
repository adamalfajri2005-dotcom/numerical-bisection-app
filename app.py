import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Numerical Solver", page_icon="🧮")
st.title("🧮 Numerical Method Solver")
st.write("Aplikasi pencari akar persamaan menggunakan **Metode Bisection**.")
st.divider()

st.sidebar.header("⚙️ Konfigurasi")
fungsi_input = st.sidebar.text_input("Masukan Fungsi f(x):", "x**2 - 5")
st.sidebar.caption("Gunakan sintaks Python, contoh: `x**2 - 5` atau `np.sin(x)`")

col1, col2 = st.sidebar.columns(2)
a = col1.number_input("Batas Bawah (a)", value=0.0)
b = col2.number_input("Batas Atas (b)", value=4.0)
iterasi = st.sidebar.slider("Jumlah Iterasi Maksimal", 10, 100, 20)
toleransi = st.sidebar.number_input("Toleransi Error", value=0.001, format="%.4f")

def f(x):
    try:
        return eval(fungsi_input)
    except:
        return None

if st.sidebar.button("🚀 HITUNG AKAR"):
    if f(a) * f(b) >= 0:
        st.error("⚠️ Error: f(a) dan f(b) harus memiliki tanda yang berlawanan (+/-).")
    else:
        data_table = []
        c = a
        found = False
        
        for i in range(iterasi):
            c = (a + b) / 2
            error = abs(b - a)
            data_table.append({
                "Iterasi": i+1, "a": a, "b": b, "c": c,
                "f(c)": f(c), "Error": error
            })
            if f(c) == 0 or error < toleransi:
                found = True
                break
            if f(a) * f(c) < 0:
                b = c
            else:
                a = c
        
        if found:
            st.success(f"✅ Akar ditemukan di x = {c:.5f}")
        else:
            st.warning(f"⚠️ Iterasi habis. Akar pendekatan di x = {c:.5f}")

        st.subheader("📈 Grafik Fungsi")
        x_vals = np.linspace(a - 1, b + 1, 100)
        y_vals = [f(val) for val in x_vals]
        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals, label=f"f(x) = {fungsi_input}")
        ax.axhline(0, color='black', linewidth=1)
        ax.axvline(c, color='red', linestyle='--', label=f'Akar (x={c:.2f})')
        ax.legend(); ax.grid(True)
        st.pyplot(fig)

        st.subheader("📊 Tabel Iterasi")
        st.table(data_table)