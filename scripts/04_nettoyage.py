import pandas as pd

df = pd.read_csv("data/ecommerce_orders_dataset.csv", parse_dates=["Order_Date"])
n_depart = len(df)

# 1. Supprimer les espaces parasites dans les textes
for col in df.columns:
    if not pd.api.types.is_numeric_dtype(df[col]) and not pd.api.types.is_datetime64_any_dtype(df[col]):
        df[col] = df[col].str.strip()

# 2. Exclure les commandes datées dans le futur (sauvegardées à part)
limite = pd.Timestamp("2026-11-26")
futures = df[df["Order_Date"] > limite]
futures.to_csv("data/commandes_futures_exclues.csv", index=False)
df = df[df["Order_Date"] <= limite].copy()

# 3. Corriger les incohérences : délai et note n'existent que pour les commandes livrées ou retournées
statuts_livres = ["Delivered", "Returned"]
df["Delivery_Days_Valid"] = df["Delivery_Days"].where(df["Order_Status"].isin(statuts_livres))
df["Review_Rating_Valid"] = df["Review_Rating"].where(df["Order_Status"].isin(statuts_livres))

# 4. Indicateurs simples
df["Returned_Flag"] = (df["Returned"] == "Yes").astype(int)
df["Counts_Revenue"] = ~df["Order_Status"].isin(["Cancelled", "Returned"])

# 5. Colonnes utiles pour l'analyse
df["Gross_Amount"] = df["Unit_Price"] * df["Quantity"]
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Age_Group"] = pd.cut(df["Customer_Age"], bins=[17, 24, 34, 44, 54, 120],
                         labels=["18-24", "25-34", "35-44", "45-54", "55+"])

# 6. Retirer la colonne non fiable
df = df.drop(columns=["Customer_Lifetime_Value"])

# 7. Sauvegarder la table propre
df.to_csv("data/commandes_propres.csv", index=False)

# 8. Rapport de contrôle
print("Lignes au départ         :", n_depart)
print("Lignes exclues (futures) :", len(futures))
print("Lignes propres           :", len(df))
print("Delivery_Days_Valid manquants :", df["Delivery_Days_Valid"].isna().sum())
print("Review_Rating_Valid manquants :", df["Review_Rating_Valid"].isna().sum())
print("Commandes comptées dans le CA :", df["Counts_Revenue"].sum())
print("CA comptabilisable :", round(df.loc[df["Counts_Revenue"], "Order_Amount"].sum(), 2))
print("Taux de retour :", round(df["Returned_Flag"].mean() * 100, 2), "%")