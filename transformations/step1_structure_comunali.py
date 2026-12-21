import os
import pandas as pd

os.makedirs("transformations/versions", exist_ok=True)

# 1. Leggiamo il file grezzo (v1) saltando le prime 3 righe di titoli
df_v1 = pd.read_excel(
    "raw/2_dati_comunali.xlsx",
    sheet_name="Comunali Mensili | Monthly data",
    skiprows=3,
    dtype=str
)

# 2. Puliamo i nomi delle colonne (teniamo solo la parte italiana prima dello '/')
df_v1.columns = [str(c).split("/")[0].strip() for c in df_v1.columns]
print("Nomi esatti delle colonne trovate:", df_v1.columns.tolist())

# 3. Separiamo automaticamente le colonne fisse (id_vars) dalle colonne dei mesi (M-01..M-12)
month_cols = [c for c in df_v1.columns if c.startswith("M-")]
id_vars = [c for c in df_v1.columns if c not in month_cols and not c.startswith("Unnamed")]

# 4. Trasformiamo da formato wide a formato long (melt)
df_v2 = df_v1.melt(
    id_vars=id_vars,
    value_vars=month_cols,
    var_name="Mese",
    value_name="Valore"
)

# 5. Salviamo v2 senza toccare raw/
df_v2.to_csv("transformations/versions/dati_comunali_v2.csv", index=False)

print(f"\nPrima (v1 dopo skiprows): {df_v1.shape[0]} righe x {df_v1.shape[1]} colonne")
print(f"Dopo  (v2 formato long):   {df_v2.shape[0]} righe x {df_v2.shape[1]} colonne")
print("\nPrime 3 righe di v2:")
print(df_v2.head(3))