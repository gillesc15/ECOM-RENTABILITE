import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("graphiques", exist_ok=True)
df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])

# Base "chiffre d'affaires" : on exclut annulées et retournées
ca = df[df["compte_dans_ca"]].copy()

def indicateurs(data, par):
    t = data.groupby(par).agg(
        CA=("montant_commande", "sum"),
        Commandes=("id_commande", "count"),
        Panier_moyen=("montant_commande", "mean"),
        Panier_median=("montant_commande", "median"),
        Profit=("montant_profit", "sum"),
    )
    t["Marge_%"] = t["Profit"] / t["CA"] * 100
    t["Part_CA_%"] = t["CA"] / t["CA"].sum() * 100
    return t.round(2)

print("=== 1. VUE D'ENSEMBLE ===")
print("CA total       :", round(ca["montant_commande"].sum(), 2))
print("Profit total   :", round(ca["montant_profit"].sum(), 2))
print("Marge globale %:", round(ca["montant_profit"].sum() / ca["montant_commande"].sum() * 100, 2))
print("Panier moyen   :", round(ca["montant_commande"].mean(), 2))
print("Panier médian  :", round(ca["montant_commande"].median(), 2))
print("Clients actifs :", ca["id_client"].nunique())

print("\n=== 2. CA PAR ANNÉE ===")
print(indicateurs(ca, "annee"))

mensuel = indicateurs(ca, "annee_mois")
plt.figure(figsize=(11, 4))
plt.plot(mensuel.index, mensuel["CA"])
plt.xticks(range(0, len(mensuel), 3), mensuel.index[::3], rotation=45)
plt.title("Chiffre d'affaires mensuel")
plt.ylabel("CA")
plt.tight_layout()
plt.savefig("graphiques/01_ca_mensuel.png", dpi=120)
plt.close()

saison = ca[ca["annee"] <= 2025].groupby("mois")["montant_commande"].sum() / 3
print("\n=== 2b. CA MOYEN PAR MOIS (2023-2025) ===")
print(saison.round(0))

dimensions = {
    "categorie_produit": "03_categorie",
    "pays": "04_pays",
    "source_trafic": "05_canal",
    "type_appareil": "06_appareil",
    "mode_paiement": "07_paiement",
    "mode_livraison": "08_livraison",
    "segment_client": "09_segment",
    "tranche_age": "10_age",
}
for col, nom in dimensions.items():
    t = indicateurs(ca, col).sort_values("CA", ascending=False)
    print(f"\n=== PAR {col.upper()} ===")
    print(t)
    t["CA"].plot(kind="bar", figsize=(8, 4), title=f"CA par {col}")
    plt.tight_layout()
    plt.savefig(f"graphiques/{nom}.png", dpi=120)
    plt.close()

print("\nGraphiques enregistrés dans le dossier 'graphiques'.")