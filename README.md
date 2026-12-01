# GgCo2e

Kode dan data pendukung paper **"Kenaikan 116.536 GgCO₂e pada Transisi 2021–2022: Dekomposisi Aditif Dua Faktor dan Audit Kontinuitas Seri Energi–Emisi Industri Manufaktur dan Konstruksi Indonesia dalam HEESI 2024"** (Paper Competition EOF 2026, subtema Sustainable Manufacturing).

Tim: Arzha Dwi Ananda Anhar Wijaya (25031554264) dan Revaldo Meisya Nadin Rifai (25031554064).

## Isi
| Berkas | Fungsi |
|---|---|
| `analisis.py` | Uji audit U1–U4 dan U7, dekomposisi aditif dua faktor, sensitivitas skenario A–E; menulis `hasil.json` |
| `grafik.py` | Membuat Gambar 1–5 ke folder `gambar/` |
| `data/data_dasar_HEESI2024.csv` | Energi industri per bahan bakar (ribu BOE), emisi 1.A.2 (GgCO₂e), tonase batu bara (ribu ton) |
| `data/penjualan_batubara_domestik.csv` | Penjualan batu bara domestik per pembeli (ton), HEESI 2024 Tabel 6.1.4 |
| `data/heesi2023_pembanding.csv` | Nilai HEESI 2023 untuk uji lintas-edisi (U2) |

## Cara menjalankan
```bash
pip install -r requirements.txt
python analisis.py
python grafik.py
```

## Sumber data
Kementerian ESDM. *Handbook of Energy & Economic Statistics of Indonesia* 2023 dan 2024. Nilai diketik ulang dari tabel PDF resmi (Tabel 5.1.1, 5.1.2, 6.1.4, 7); periksa kembali terhadap dokumen sumber.

## Catatan
- Dekomposisi ini dua faktor (energi bahan bakar dan intensitas implisit), **bukan** LMDI lengkap.
- Emisi 2023–2024 berstatus sementara (verifikasi KLH menurut catatan HEESI 2024).
- Tidak ada klaim kausal atau klaim penurunan emisi.
