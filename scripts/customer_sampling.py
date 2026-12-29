"""Ambil sampel UCI Online Retail dengan mempertahankan riwayat tiap pelanggan."""
import random
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/Online Retail.xlsx"
OUTPUT = ROOT / "data/sampled/Online_Retail_RFM_100k.xlsx"
TARGET = 100_000
SEED = 42


def select_customers(counts, target=TARGET, seed=SEED):
    """Pilih ID secara acak selama seluruh barisnya muat dalam kuota."""
    ids = sorted(counts.index.tolist())
    random.Random(seed).shuffle(ids)
    selected = []
    remaining = target
    for customer in ids:
        size = int(counts.at[customer])
        if size <= remaining:
            selected.append(customer)
            remaining -= size
        if remaining == 0:
            return selected
    raise ValueError(f"Kuota belum terpenuhi, tersisa {remaining} baris.")


def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Ekstrak file asli UCI ke {SOURCE}")
    if OUTPUT.exists():
        raise FileExistsError(f"Pindahkan atau ganti nama file lama dahulu: {OUTPUT}")

    # Pertahankan kode produk, teks asli dan baris pembatalan.
    df = pd.read_excel(SOURCE, engine="openpyxl", keep_default_na=False,
                       na_values=[""], dtype={"InvoiceNo": object, "StockCode": object})
    # value_counts mengabaikan ID kosong. Tidak perlu menyalin seluruh tabel.
    counts = df["CustomerID"].value_counts(dropna=True)
    selected = select_customers(counts)
    sample = df.loc[df["CustomerID"].isin(selected)].copy()
    actual = sample["CustomerID"].value_counts().sort_index()
    pd.testing.assert_series_equal(actual, counts.loc[selected].sort_index())
    if len(sample) != TARGET or sample["CustomerID"].isna().any():
        raise ValueError("Jumlah baris atau ID pelanggan tidak valid.")

    print(f"Sumber: {len(df):,} baris | ID kosong: {df.CustomerID.isna().sum():,}")
    print(f"Sampel: {len(sample):,} baris | Pelanggan: {len(actual):,}")
    del df
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    sample.to_excel(OUTPUT, sheet_name="Online Retail", index=False, engine="openpyxl")
    print(f"Tersimpan di {OUTPUT}")


if __name__ == "__main__":
    main()
