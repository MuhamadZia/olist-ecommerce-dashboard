# Olist E-commerce Dashboard (Local, tanpa ngrok)

Dashboard Streamlit ini adalah hasil konversi dari notebook Google Colab.
Semua kode ngrok (`pyngrok`, `run_streamlit()`, token Colab) sudah dihapus
karena untuk menjalankan Streamlit secara lokal kita tidak butuh tunnel apa pun —
Streamlit sudah otomatis membuka server di `http://localhost:8501`.

## Struktur folder

```
streamlit_dashboard/
├── streamlit_dashboard_app.py         # file utama, jalankan ini
├── best_and_worst_product_categories.py
├── customer_domicilies.py
├── helper_function.py
├── product_category_review.py
├── requirements.txt
└── dataset/                          # taruh 4 file csv di sini
    ├── customers_cleaned_dataset.csv
    ├── order_items_purchase_time_dataset.csv
    ├── products_cleaned_dataset.csv
    └── order_reviews_cleaned_dataset.csv
```

## Cara menjalankan

1. **(Opsional tapi disarankan)** Buat virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

2. **Install dependency:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Siapkan dataset**
   Salin 4 file CSV yang sama seperti yang dipakai di Colab ke dalam folder
   `dataset/` (nama file harus sama persis seperti di atas). Di Colab dulu
   path-nya `/content/dataset/...`, sekarang cukup folder relatif `dataset/`
   di sebelah file app ini.

4. **Jalankan aplikasi:**
   ```bash
   streamlit run streamlit_dashboard_app.py
   ```

   Browser akan otomatis terbuka ke `http://localhost:8501`. Kalau tidak,
   buka manual URL tersebut.

5. **Hentikan aplikasi:** tekan `Ctrl + C` di terminal.

## Catatan

- Fitur word cloud butuh koneksi internet karena memakai `deep-translator`
  (Google Translate) untuk menerjemahkan review ke bahasa Inggris.
- Kalau port 8501 sudah dipakai proses lain, jalankan dengan port berbeda:
  ```bash
  streamlit run streamlit_dashboard_app.py --server.port 8502
  ```
