# Validasi paket
Angka dibandingkan dengan output tersimpan pada notebook kelompok:
| Indikator | Data paket | Notebook |
|---|---:|---:|
| Baris bersih | 776577 | 776577 |
| Invoice | 36594 | 36594 |
| Pelanggan | 5852 | 5852 |
| Kode produk | 4619 | 4619 |
| Negara | 41 | 41 |
| Penjualan (£) | 17068567.97 | 17068567.97 |
| Champions | 1110 | 1110 |
| At-Risk Customers | 1470 | 1470 |
| New / Promising Customers | 1220 | 1220 |
| Lost Customers | 2052 | 2052 |
| Frequent itemsets | 995 | 995 |
| Association rules keseluruhan | 480 | 480 |
| Aturan Champions | 52 | 52 |
| Aturan At-Risk | 15 | 15 |
| Aturan New / Promising | 20 | 20 |
| Aturan Lost | 2 | 2 |

Pemeriksaan fungsional: Streamlit AppTest untuk enam menu, pencarian CustomerID 12347, dan filter empat segmen pada pola pembelian. Pengujian lokal bukan deployment Streamlit Cloud; tampilan di browser dan akses GitHub/Cloud belum diuji langsung.

Lingkungan uji: Python 3.12, Streamlit 1.45.1, pandas 2.2.3, Plotly 5.24.1, NumPy 2.3.5, PyArrow 26.0.1. requirements.txt memakai NumPy 1.26.4 dan PyArrow 19.0.1 yang lebih konservatif; instalasi bersih dengan versi tersebut belum diuji.
