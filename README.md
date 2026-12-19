# Dashboard Analitik Ritel
Final Project Data Mining dan Visualisasi · Kelompok 7 · Statistika ITS

Analisis Online Retail II (1 Desember 2009–9 Desember 2011): RFM, K-Means, dan Market Basket Analysis (Apriori). Semua tabel hasil analisis telah disiapkan; aplikasi tidak melatih ulang model ketika dibuka.

## 1. Menjalankan di laptop
1. Ekstrak ZIP. Buka folder Ritel yang berisi app.py.
2. Pastikan Python 3.11 atau 3.12 tersedia. Disarankan membuat virtual environment.
3. Di terminal pada folder Ritel, jalankan:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Di Windows, alternatifnya klik dua kali Jalankan.bat. Pemasangan pertama memerlukan internet. Biarkan terminal tetap terbuka; tekan Ctrl+C untuk berhenti.

## 2. Deployment ke GitHub dan Streamlit Community Cloud
1. Buat repositori GitHub (misalnya dashboard-analitik-ritel). Pertimbangkan repositori privat untuk membatasi akses ke data transaksi.
2. Ekstrak ZIP. Unggah SELURUH isi folder Ritel ke root repositori, termasuk folder data/ dan .streamlit/. Jangan unggah ZIP saja. Gunakan Git atau GitHub Desktop agar folder tersembunyi .streamlit tidak tertinggal.
3. Commit dan push ke branch main.
4. Buka https://share.streamlit.io/, masuk menggunakan akun yang memiliki akses ke repositori, lalu buat aplikasi.
5. Pilih repositori, branch main, dan main file path app.py. Jika Ritel diletakkan sebagai subfolder repositori, main file path adalah Ritel/app.py.
6. Pilih Python 3.12 bila opsi tersedia, lalu deploy. Streamlit memasang pustaka dari requirements.txt secara otomatis.
7. Buka tautan aplikasi dan periksa seluruh menu. Jika muncul error, lihat log aplikasi; pastikan nama file di data/ persis seperti daftar di bawah.
   
Periksa pengaturan akses aplikasi sebelum membagikan URL. Aplikasi berisi customer ID historis dari dataset publik dan riwayat transaksi; tidak ada autentikasi tambahan di dalam app.py.

## 3. Isi paket
- app.py — aplikasi dan desain glassmorphism putih, biru, kuning; enam halaman.
- requirements.txt — daftar dependensi Python.
- .streamlit/config.toml — pengaturan tema.
- Jalankan.bat — peluncur Windows.
- data/transactions.parquet — 776.577 baris transaksi bersih.
- data/rfm_segments.parquet — 5.852 profil RFM, cluster, segmen, koordinat PCA.
- data/cluster_evaluation.csv — evaluasi K-Means k=2 sampai 10.
- data/frequent_itemsets.csv — 995 itemset keseluruhan.
- data/association_rules.csv — 480 aturan keseluruhan dan 89 aturan per segmen; kolom Segmen membedakannya.
- VALIDASI.md — pemeriksaan angka terhadap output notebook.

## 4. Cara memakai dashboard
- Ringkasan: KPI, kontribusi penjualan segmen, tren.
- Eksplorasi transaksi: filter periode, negara, segmen; peringkat, heatmap, unduhan CSV.
- Segmen pelanggan: contoh ID 12347, ringkasan RFM, boxplot, PCA, heatmap profil.
- Pola pembelian: filter support, confidence, lift, produk/ukuran kombinasi; grafik dan daftar aturan.
- Rekomendasi: pilih segmen dan produk, tampilkan produk pelengkap dan strategi pemasaran.
- Data & metode: pembersihan, evaluasi k, indikator RFM, penjelasan Apriori.

Filter transaksi hanya memengaruhi halaman Eksplorasi transaksi. Segmen dan aturan asosiasi dihitung dari seluruh periode, bukan dihitung ulang setelah filter tanggal. Keranjang Apriori memuat sedikitnya dua kode produk berbeda. CSV menyimpan support dan confidence sebagai proporsi 0–1. Nilai penjualan dalam GBP (£), bukan laba. Hubungan historis bukan jaminan bahwa promosi akan efektif.

## 5. Sumber
Notebook Syntax_FP_DMV (1).ipynb dan PPT FINAL PROJECT DMV Kelompok 7.
Chen, D. (2019). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D — CC BY 4.0 https://creativecommons.org/licenses/by/4.0/

Data telah dibersihkan, nama produk diseragamkan, dan diproses sesuai analisis kelompok.
