"""
Dekomposisi aditif dua faktor dan audit kontinuitas seri energi-emisi industri Indonesia.
Sumber data : HEESI 2024 (Tabel 5.1.1, 5.1.2, 6.1.4, 7) dan HEESI 2023 (pembanding).
Jalankan    : python analisis.py   ->  mencetak hasil dan menulis hasil.json
"""
import json
import numpy as np
import pandas as pd

d = pd.read_csv("data/data_dasar_HEESI2024.csv").set_index("tahun")
j = pd.read_csv("data/penjualan_batubara_domestik.csv").set_index("tahun")
p = pd.read_csv("data/heesi2023_pembanding.csv").set_index("tahun")

# ---- Variabel utama ------------------------------------------------------
E_fuel = d["total_industri_kBOE"] - d["listrik_kBOE"]   # energi bahan bakar (ribu BOE)
C = d["emisi_1A2_GgCO2e"]                               # emisi kategori 1.A.2 (GgCO2e)
I = C / E_fuel                                          # intensitas implisit


# ---- Dekomposisi aditif dua faktor (bobot rata-rata logaritmik) ----------
def L(c1, c0):
    return (c1 - c0) / (np.log(c1) - np.log(c0))


def dekomposisi(E, t0, t1):
    c0, c1, e0, e1 = C[t0], C[t1], E[t0], E[t1]
    w = L(c1, c0)
    dE = w * np.log(e1 / e0)                 # efek energi
    dI = w * np.log((c1 / e1) / (c0 / e0))   # efek intensitas implisit
    return {"dC": c1 - c0, "efek_energi": dE, "efek_intensitas": dI}


periode = [(2014, 2021), (2021, 2022), (2022, 2024), (2014, 2024)]
hasil = {f"{a}-{b}": dekomposisi(E_fuel, a, b) for a, b in periode}

# ---- Sensitivitas (skenario A-E) -----------------------------------------
ton = d["tonase_batubara_ribu_ton"]
coal = d["batubara_kBOE"]
skenario = {
    "A dasar": E_fuel,
    "B faktor 3,4554": E_fuel - coal + ton * 3.4554,
    "C faktor 4,2000": E_fuel - coal + ton * 4.2,
    "D incl. listrik": d["total_industri_kBOE"],
    "E excl. biomassa": E_fuel - d["biomassa_kBOE"],
}
sens = {k: {f"{a}-{b}": dekomposisi(v, a, b) for a, b in periode} for k, v in skenario.items()}

# ---- Audit U1-U4 ----------------------------------------------------------
komponen = d[["batubara_kBOE", "gas_kBOE", "BBM_kBOE", "listrik_kBOE", "biomassa_kBOE",
              "LPG_kBOE", "briket_kBOE", "panasbumi_kBOE"]].sum(axis=1)
audit = {
    "U1_selisih_maks_kBOE": float((komponen - d["total_industri_kBOE"]).abs().max()),
    "U2_identik_dengan_HEESI2023": bool(
        (p["total_industri_kBOE"] == d.loc[p.index, "total_industri_kBOE"]).all()
        and (p["batubara_kBOE"] == d.loc[p.index, "batubara_kBOE"]).all()
        and (p["tonase_batubara_ribu_ton"] == d.loc[p.index, "tonase_batubara_ribu_ton"]).all()),
    "U3_faktor_konversi": (coal / ton).round(4).to_dict(),
    "U4_selisih_tonase_ribu_ton": (
        (j["total_ton"] - j["pembangkit_ton"] - j["briket_ton"]) / 1000 - ton).abs().round(2).to_dict(),
    "U7_korelasi_level": float(np.corrcoef(E_fuel, C)[0, 1]),
    "U7_korelasi_selisih": float(np.corrcoef(np.diff(E_fuel), np.diff(C))[0, 1]),
}

if __name__ == "__main__":
    out = {"dekomposisi": hasil, "sensitivitas": sens, "audit": audit}
    json.dump(out, open("hasil.json", "w"), indent=1, ensure_ascii=False, default=float)
    for k, v in hasil.items():
        print(k, {a: round(b) for a, b in v.items()})
    print("Audit:", audit["U1_selisih_maks_kBOE"], audit["U2_identik_dengan_HEESI2023"])
