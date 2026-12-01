import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("graphiques", exist_ok=True)
df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])
ca = df[df["compte_dans_ca"]].copy()

# --- 0. Contrôle : comment le profit est-il calculé ? ---
base1 = ca["montant_commande"] * ca["marge_pct"] / 100
base2 = (ca["montant_brut"] - ca["montant_remise"]) * ca["marge_pct"] / 100
print("0. Écart moyen profit vs (montant_commande x marge) :", round((base1 - ca["montant_profit"]).abs().mean(), 3))
print("   Écart moyen profit vs ((brut - remise) x marge)   :", round((base2 - ca["montant_profit"]).abs().mean(), 3))

# --- 1. Indicateurs par niveau de remise ---
t = ca.groupby("remise_pct").agg(
    Commandes=("id_commande", "count"),
    Quantite_moy=("quantite", "mean"),
    Panier_moyen=("montant_commande", "mean"),
    Panier_median=("montant_commande", "median"),
    CA=("montant_commande", "sum"),
    Profit=("montant_profit", "sum"),
)
t["Profit_par_commande"] = t["Profit"] / t["Commandes"]
t["Marge_%"] = t["Profit"] / t["CA"] * 100
t["Part_commandes_%"] = t["Commandes"] / t["Commandes"].sum() * 100
print("\n1. INDICATEURS PAR NIVEAU DE REMISE")
print(t.round(2).to_string())

# --- 2. Effet de mix : les remises sont-elles réparties pareil selon la catégorie ? ---
print("\n2a. Répartition des remises par catégorie (% des commandes de la catégorie)")
print((pd.crosstab(ca["categorie_produit"], ca["remise_pct"], normalize="index") * 100).round(1).to_string())

print("\n2b. Remise moyenne par catégorie")
print(ca.groupby("categorie_produit")["remise_pct"].mean().round(2).sort_values(ascending=False))

g = ca.groupby(["categorie_produit", "remise_pct"])[["montant_profit", "montant_commande"]].sum()
g["Marge_%"] = g["montant_profit"] / g["montant_commande"] * 100
print("\n2c. Marge (%) par catégorie et par niveau de remise")
print(g["Marge_%"].unstack().round(1).to_string())

# --- 3. Coupons ---
c = ca.groupby("coupon_utilise").agg(
    Commandes=("id_commande", "count"),
    Remise_moy=("remise_pct", "mean"),
    Panier_moyen=("montant_commande", "mean"),
    Profit_par_commande=("montant_profit", "mean"),
    CA=("montant_commande", "sum"),
    Profit=("montant_profit", "sum"),
)
c["Marge_%"] = c["Profit"] / c["CA"] * 100
print("\n3a. COUPON UTILISÉ OU NON")
print(c.round(2).to_string())

print("\n3b. Niveau de remise selon le coupon (% des commandes)")
print((pd.crosstab(ca["coupon_utilise"], ca["remise_pct"], normalize="index") * 100).round(1).to_string())

# --- 4. Coût global des remises ---
total_remises = ca["montant_remise"].sum()
print("\n4. Remises accordées :", round(total_remises, 2))
print("   Part dans le montant brut (%) :", round(total_remises / ca["montant_brut"].sum() * 100, 2))

# --- 5. Graphique ---
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
t["Marge_%"].plot(ax=axes[0], marker="o", title="Marge (%) selon la remise")
axes[0].set_xlabel("Remise (%)")
t["Profit_par_commande"].plot(kind="bar", ax=axes[1], title="Profit moyen par commande selon la remise")
axes[1].set_xlabel("Remise (%)")
plt.tight_layout()
plt.savefig("graphiques/11_remises.png", dpi=120)
plt.close()
print("\nGraphique : graphiques/11_remises.png")