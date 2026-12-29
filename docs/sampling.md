# Pengambilan sampel pelanggan

**Tujuan.** Mengurangi beban Excel dengan menjaga seluruh detail transaksi setiap pelanggan terpilih selama periode pengamatan. Satu baris mewakili detail barang. Satu invoice bisa mencakup beberapa baris.

| Tahap | Baris | ID unik terisi |
|---|---:|---:|
| Data sumber UCI | 541.909 | 4.372 |
| Setelah mengecualikan ID kosong | 406.829 | 4.372 |
| Sampel untuk analisis | 100.000 | 1.125 |

1. Abaikan 135.080 baris tanpa CustomerID saat menghitung ukuran tiap kelompok.
2. Urutkan ID, lalu acak menggunakan random.Random(42) dari Python.
3. Ambil seluruh baris pelanggan jika muat dalam kuota. Jika tidak muat, lanjutkan ke ID berikutnya.
4. Pertahankan urutan baris sumber. Bandingkan jumlah baris setiap ID terpilih dengan sumber dan pastikan totalnya 100.000.

Pembatalan masih ada. Hitung Frequency dari jumlah invoice pembelian unik per pelanggan setelah menentukan aturan transaksi valid. Jumlah pelanggan yang layak untuk analisis RFM bisa berubah setelah pembersihan.

**Keterbatasan.** Menjelang kuota penuh, pelanggan dengan riwayat pendek lebih mudah masuk. Data tanpa ID tidak tercakup. Kesimpulan berlaku untuk sampel, dan total penjualan sampel tidak mewakili total perusahaan.

## Reproduksi

Jika hanya ingin melakukan analisis Excel, buka sampel yang tersedia. Untuk menguji skrip, pindahkan dahulu sampel yang sudah ada ke luar repo agar tidak tertimpa. Ikuti [petunjuk data sumber](../data/raw/README.md). Jalankan dari direktori utama repo di lingkungan Python 3.11 atau 3.12.

```bash
python -m pip install -r requirements.txt
python scripts/customer_sampling.py
```

Keluaran disimpan di `data/sampled/Online_Retail_RFM_100k.xlsx`. Skrip memuat sumber lengkap ke memori. Jika laptop terbatas, gunakan sampel yang sudah tersedia. Format tampilan workbook hasil ekspor pandas dapat berbeda dari sampel awal.
