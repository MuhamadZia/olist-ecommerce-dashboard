# Olist E-commerce Dashboard

Dashboard Streamlit ini adalah hasil dari analisis data saya untuk Olist Ecommerce (https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Dashboard ini menunjukan product category trending terhadap customer geolocation secara local (state) maupun global. Tujuan dashboard ini adalah untuk mengetahui tindakan bisnis yang lebih optimal untuk state tertentu maupun global.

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

- Kalau port 8501 sudah dipakai proses lain, jalankan dengan port berbeda:
  ```bash
  streamlit run streamlit_dashboard_app.py --server.port 8502
  ```
