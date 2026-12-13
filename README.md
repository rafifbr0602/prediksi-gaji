# R7U

- Nama: Rafi Febriwan
- NPM: 202343501643

# Prediksi Gaji Berdasarkan Pengalaman Kerja

Aplikasi web (Streamlit) untuk memprediksi **Salary** berdasarkan lama pengalaman kerja memakai model Linear Regression (dataset Salary_dataset.csv).

## Fitur input

Years Experience (lama pengalaman kerja dalam tahun).

## Hasil evaluasi model

| Metrik | Nilai |
|--------|-------|
| R²     | 0.9347 |
| MAE    | 5,057.00 |
| RMSE   | 6,229.17 |

## Cara menjalankan

```
pip install -r requirements.txt
streamlit run app.py
```

Model berada di `model_gaji_linear_regression.pth` (satu folder dengan `app.py`).

## Struktur

- `app.py` – antarmuka & prediksi
- `model_gaji_linear_regression.pth` – model hasil Colab
- `requirements.txt`
