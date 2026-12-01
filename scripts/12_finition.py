import pandas as pd

df = pd.read_csv("data/commandes_powerbi.csv", parse_dates=["date_commande"])

df["ville"] = df["ville"].replace({"London": "Londres", "Dubai": "Dubaï", "Riyadh": "Riyad"})
df["statut_membre"] = df["statut_membre"].replace({"Gold": "Or", "Silver": "Argent", "Platinum": "Platine"})

df["tranche_delai"] = pd.cut(df["delai_livraison_valide"], bins=[-1, 2, 4, 6, 8, 13],
                             labels=["0-2 j", "3-4 j", "5-6 j", "7-8 j", "9-13 j"])

df.to_csv("data/commandes_powerbi.csv", index=False, encoding="utf-8-sig")
print(sorted(df["ville"].unique()))
print(sorted(df["statut_membre"].unique()))
print(df["tranche_delai"].value_counts(dropna=False).sort_index())