# Prediksi Gaji (Linear Regression)

Aplikasi web sederhana untuk memperkirakan gaji berdasarkan lama pengalaman kerja.
Model dilatih dengan scikit-learn di Google Colab, lalu bobotnya dipindahkan ke
`torch.nn.Linear` dan disimpan sebagai `model_gaji.pth`.

## Menjalankan

    pip install -r requirements.txt
    streamlit run app.py

## Isi repository

- `app.py`: antarmuka pengguna (Streamlit)
- `model_gaji.pth`: model
- `Rafi_Febriwan.ipynb`: notebook pelatihan dan ekspor model
- `requirements.txt`: daftar pustaka

## Hasil evaluasi (data uji)

R² 0,9347, MAE 5.057,00, RMSE 6.229,17
