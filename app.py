from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = Path(__file__).parent / "model_gaji_linear_regression.pth"
# Rentang pengalaman pada dataset yang dipakai melatih model
MIN_TAHUN, MAKS_TAHUN = 1.2, 10.6


@st.cache_resource
def muat_model(waktu_ubah):
    """Muat model scikit-learn. Dimuat ulang jika file model diganti."""
    return joblib.load(MODEL_PATH)


def prediksi(model, daftar_tahun):
    data = pd.DataFrame({"YearsExperience": daftar_tahun})
    return model.predict(data).tolist()


st.set_page_config(page_title="Prediksi Gaji", page_icon="💼")
st.title("Prediksi gaji dari pengalaman kerja")
st.write("Masukkan lama pengalaman kerja untuk melihat perkiraan gajinya.")

if not MODEL_PATH.exists():
    st.error(f"File {MODEL_PATH.name} tidak ditemukan. Letakkan di folder yang sama dengan app.py.")
    st.stop()

model = muat_model(MODEL_PATH.stat().st_mtime)

tahun = st.number_input(
    "Pengalaman kerja (tahun)", min_value=0.0, max_value=40.0, value=4.0, step=0.1
)
gaji = prediksi(model, [tahun])[0]
st.metric("Perkiraan gaji", f"{gaji:,.2f}")
st.caption("Satuan gaji mengikuti dataset Salary_dataset.csv.")

if not MIN_TAHUN <= tahun <= MAKS_TAHUN:
    st.warning(
        f"Data latih hanya mencakup {MIN_TAHUN}–{MAKS_TAHUN} tahun, "
        "sehingga prediksi di luar rentang ini kurang dapat diandalkan."
    )

st.subheader("Garis regresi model")
xs = [i / 10 for i in range(int(MIN_TAHUN * 10), int(MAKS_TAHUN * 10) + 1)]
grafik = pd.DataFrame({"Pengalaman (tahun)": xs, "Perkiraan gaji": prediksi(model, xs)})
st.line_chart(grafik, x="Pengalaman (tahun)", y="Perkiraan gaji")

st.subheader("Kinerja model pada data uji")
kolom = st.columns(3)
kolom[0].metric("R²", "0.9347")
kolom[1].metric("MAE", "5,057.00")
kolom[2].metric("RMSE", "6,229.17")