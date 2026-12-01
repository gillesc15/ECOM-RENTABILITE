import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

os.makedirs("graphiques", exist_ok=True)
df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])

# Population exposée : commandes livrées ou retournées
exp = df[df["statut_commande"].isin(["Delivered", "Returned"])].copy()

print("=== 1. TAUX DE RETOUR GLOBAL ===")
print("Commandes exposées :", len(exp))
print("Retours            :", exp["retour_indicateur"].sum())
print("Taux de retour (%) :", round(exp["retour_indicateur"].mean() * 100, 2))

def taux(data, par):
    t = data.groupby(par, observed=True).agg(
        Commandes=("id_commande", "count"),
        Retours=("retour_indicateur", "sum"),
    )
    t["Taux_retour_%"] = (t["Retours"] / t["Commandes"] * 100).round(2)
    # Test du khi-deux : l'écart entre groupes peut-il être dû au hasard ?
    tableau = pd.crosstab(data[par], data["retour_indicateur"])
    p = chi2_contingency(tableau)[1]
    return t, p

# Regroupements utiles
exp["tranche_delai"] = pd.cut(exp["delai_livraison_valide"], bins=[-1, 2, 4, 6, 8, 13],
                              labels=["0-2 j", "3-4 j", "5-6 j", "7-8 j", "9-13 j"])

print("\n=== 2. TAUX DE RETOUR PAR DIMENSION ===")
dimensions = ["categorie_produit", "remise_pct", "coupon_utilise", "tranche_delai",
              "mode_livraison", "pays", "source_trafic", "type_appareil",
              "mode_paiement", "segment_client", "tranche_age", "region_entrepot"]
for col in dimensions:
    t, p = taux(exp, col)
    verdict = "ECART SIGNIFICATIF" if p < 0.05 else "pas de difference nette"
    print(f"\n--- {col} (p = {p:.4f} : {verdict}) ---")
    print(t.to_string())

# --- 3. Retours et satisfaction ---
print("\n=== 3. NOTE MOYENNE : retournée vs non retournée ===")
print(exp.groupby("retourne")["note_avis_valide"].agg(["count", "mean", "median"]).round(2))

print("\n=== 3b. NOTE MOYENNE PAR TRANCHE DE DÉLAI ===")
print(exp.groupby("tranche_delai", observed=True)["note_avis_valide"].mean().round(2))

print("\n=== 3c. NOTE MOYENNE PAR MODE DE LIVRAISON ===")
print(exp.groupby("mode_livraison")["note_avis_valide"].mean().round(2))

# --- 4. Coût des retours ---
ret = exp[exp["retour_indicateur"] == 1]
print("\n=== 4. COÛT DES RETOURS ===")
print("Montant des commandes retournées :", round(ret["montant_commande"].sum(), 2))
print("Part du montant des commandes exposées (%) :",
      round(ret["montant_commande"].sum() / exp["montant_commande"].sum() * 100, 2))
print("Profit associé aux commandes retournées :", round(ret["montant_profit"].sum(), 2))

cout = exp.groupby("categorie_produit").apply(
    lambda g: pd.Series({
        "Valeur_retournee": g.loc[g["retour_indicateur"] == 1, "montant_commande"].sum(),
        "Taux_retour_%": g["retour_indicateur"].mean() * 100,
    }), include_groups=False
).sort_values("Valeur_retournee", ascending=False).round(2)
print("\n=== 4b. VALEUR RETOURNÉE PAR CATÉGORIE ===")
print(cout.to_string())

# --- 5. Graphique ---
t_cat, _ = taux(exp, "categorie_produit")
t_cat["Taux_retour_%"].sort_values().plot(kind="barh", figsize=(7, 4), title="Taux de retour par catégorie (%)")
plt.tight_layout()
plt.savefig("graphiques/12_retours_categorie.png", dpi=120)
plt.close()
print("\nGraphique : graphiques/12_retours_categorie.png")