# Customer Behavior & RFM Segmentation Analysis Using Microsoft Excel

> Analisis perilaku dan segmentasi pelanggan untuk mendukung pengambilan keputusan bisnis berbasis data.

**Status Proyek:** 🚧 Dalam Pengerjaan — Business Understanding

## 1. Gambaran Umum Proyek

Proyek ini bertujuan untuk menganalisis perilaku pembelian pelanggan
pada perusahaan retail online menggunakan metode Recency, Frequency,
dan Monetary (RFM).

Melalui analisis ini, pelanggan akan dikelompokkan berdasarkan
waktu pembelian terakhir, frekuensi transaksi, dan total nilai
pembelian.

Hasil analisis diharapkan dapat membantu perusahaan memahami
karakteristik pelanggan, mengidentifikasi pelanggan bernilai tinggi,
serta merancang strategi pemasaran dan retensi pelanggan yang
lebih tepat sasaran.

## 2. Business Understanding

### 2.1 Latar Belakang

Dalam industri e-commerce, setiap pelanggan memiliki karakteristik
dan pola pembelian yang berbeda. Beberapa pelanggan melakukan
transaksi secara rutin dengan nilai pembelian tinggi, sementara
pelanggan lainnya hanya melakukan pembelian sesekali.

Perbedaan perilaku tersebut menjadi tantangan bagi perusahaan
dalam menentukan strategi pemasaran yang efektif.

Melalui pendekatan RFM Analysis, perusahaan dapat mengelompokkan
pelanggan berdasarkan riwayat transaksi untuk mendukung
pengambilan keputusan bisnis yang lebih terarah.

### 2.2 Permasalahan Bisnis

Dalam studi kasus ini, perusahaan menghadapi beberapa tantangan
bisnis sebagai berikut.

- Kesulitan dalam mengidentifikasi pelanggan bernilai tinggi.
- Belum optimalnya segmentasi pelanggan berdasarkan perilaku pembelian.
- Kesulitan dalam mengidentifikasi pelanggan yang berisiko tidak kembali.
- Perlunya strategi pemasaran yang sesuai dengan karakteristik pelanggan.
- Perlunya optimalisasi alokasi sumber daya pemasaran.

### 2.3 Tujuan Proyek

- Menganalisis pola dan perilaku pembelian pelanggan.
- Mengidentifikasi pelanggan dengan kontribusi pendapatan terbesar.
- Mengelompokkan pelanggan menggunakan metode RFM.
- Mengidentifikasi pelanggan yang berisiko menjadi tidak aktif.
- Membangun dashboard interaktif menggunakan Microsoft Excel.
- Memberikan rekomendasi bisnis berdasarkan hasil analisis data.

### 2.4 Pertanyaan Bisnis

#### Customer Behavior

1. Berapa jumlah pelanggan unik yang melakukan pembelian?
2. Berapa rata-rata nilai setiap pesanan (Average Order Value)?
3. Berapa persentase pelanggan yang melakukan pembelian berulang?
4. Bagaimana tren pendapatan perusahaan setiap bulan?

#### Customer Segmentation

5. Bagaimana distribusi pelanggan berdasarkan segmentasi RFM?
6. Segmen pelanggan mana yang memberikan kontribusi pendapatan terbesar?
7. Berapa banyak pelanggan bernilai tinggi yang berisiko tidak aktif?

#### Business Recommendations

8. Segmen pelanggan mana yang perlu diprioritaskan dalam program loyalitas?
9. Segmen pelanggan mana yang membutuhkan strategi reaktivasi?
10. Strategi pemasaran apa yang dapat diterapkan pada setiap segmen?

## 3. Dataset

Dataset yang digunakan adalah Online Retail Dataset dari
UCI Machine Learning Repository yang berisi riwayat transaksi
perusahaan retail online berbasis di Inggris.

| Informasi | Keterangan |
|---|---|
| Nama Dataset | Online Retail |
| Sumber | UCI Machine Learning Repository |
| Industri | E-Commerce / Online Retail |
| Jumlah Baris Asli | 541.909 |
| Jumlah Baris Sampel | 100.000 |
| CustomerID Unik dalam Sampel | 1.125 |
| Jumlah Kolom | 8 |
| Periode | 1 Desember 2010 – 9 Desember 2011 |
| Mata Uang | GBP (£) |
| Format Data | XLSX |

### Sumber Dataset

- [UCI Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail)
- [Download Original Dataset](https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip)
- [Dataset DOI](https://doi.org/10.24432/C5BW33)

### Referensi

Chen, D. (2015). Online Retail.
UCI Machine Learning Repository.
https://doi.org/10.24432/C5BW33

Lisensi dataset: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### Metode Sampling

Untuk meningkatkan efisiensi pengolahan data menggunakan
Microsoft Excel, dilakukan pengambilan sampel berdasarkan
CustomerID menggunakan Python.

CustomerID diacak menggunakan random seed 42. Seluruh riwayat
transaksi pelanggan terpilih dipertahankan selama jumlah barisnya
masih sesuai dengan kapasitas sampel yang ditentukan.

Proses tersebut menghasilkan 100.000 baris data dari
1.125 pelanggan unik.

Metode ini bertujuan untuk mempertahankan riwayat transaksi
masing-masing pelanggan selama periode pengamatan.

Hasil analisis akan diinterpretasikan berdasarkan sampel yang
digunakan dengan mempertimbangkan keterbatasan metode sampling.

## 4. Metodologi RFM

RFM merupakan metode segmentasi pelanggan berdasarkan tiga
indikator utama perilaku pembelian.

| Indikator | Definisi |
|---|---|
| Recency (R) | Jumlah hari sejak pembelian terakhir pelanggan |
| Frequency (F) | Jumlah pesanan unik yang dilakukan pelanggan |
| Monetary (M) | Total nilai pembelian pelanggan |

Ketiga indikator tersebut akan digunakan untuk menentukan skor
dan mengelompokkan pelanggan berdasarkan karakteristik
perilaku pembelian mereka.

## 5. Tools & Technologies

| Tools | Kegunaan |
|---|---|
| Microsoft Excel 2021 | Pengolahan dan analisis data |
| Power Query | Data cleaning dan transformasi data |
| Excel Formulas | Perhitungan metrik dan RFM scoring |
| Pivot Table | Agregasi dan eksplorasi data |
| Pivot Chart | Visualisasi data |
| Slicer | Filter dashboard interaktif |
| Python (Pandas) | Sampling dan validasi dataset |

## 6. Tahapan Pengerjaan

- [x] Dataset Selection
- [x] Dataset Sampling
- [ ] Business Understanding
- [ ] Data Understanding
- [ ] Data Dictionary
- [ ] Data Cleaning
- [ ] Data Transformation
- [ ] Data Validation
- [ ] Exploratory Data Analysis (EDA)
- [ ] RFM Calculation
- [ ] RFM Scoring
- [ ] Customer Segmentation
- [ ] Interactive Dashboard
- [ ] Business Insights
- [ ] Business Recommendations
- [ ] Final Documentation

## 7. Target Output

- Dataset yang telah dibersihkan dan divalidasi.
- Analisis deskriptif perilaku pelanggan.
- Segmentasi pelanggan menggunakan metode RFM.
- Dashboard interaktif menggunakan Microsoft Excel.
- Identifikasi peluang peningkatan retensi pelanggan.
- Rekomendasi strategi pemasaran berbasis data.

## 8. Author

**Ilham Notohusodo**

Data Science Student | Aspiring Data Analyst

- [GitHub](https://github.com/IlhamNotohusodo)

---

*Proyek ini merupakan proyek portofolio independen yang
dikembangkan sebagai bentuk penerapan keterampilan analisis
data dalam menyelesaikan permasalahan bisnis.*
