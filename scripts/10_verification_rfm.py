import pandas as pd

df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])
ca = df[df["compte_dans_ca"]].copy()
rfm = pd.read_csv("data/clients_rfm.csv")[["id_client", "segment_rfm"]]
ca = ca.merge(rfm, on="id_client", how="left")

# 1. Intervalle entre deux commandes successives d'un même client
ca = ca.sort_values(["id_client", "date_commande"])
ca["jours_depuis_precedente"] = ca.groupby("id_client")["date_commande"].diff().dt.days
print("=== 1. JOURS ENTRE DEUX COMMANDES D'UN MÊME CLIENT ===")
print(ca["jours_depuis_precedente"].describe().round(1).to_string())

# 2. Part de l'électronique dans le CA de chaque profil
t = ca.pivot_table(index="segment_rfm", columns="categorie_produit",
                   values="montant_commande", aggfunc="sum")
part = (t.div(t.sum(axis=1), axis=0) * 100).round(1)
print("\n=== 2. PART DE L'ÉLECTRONIQUE DANS LE CA DU PROFIL (%) ===")
print(part["Electronics"].sort_values(ascending=False).to_string())

# 3. Panier médian par profil
print("\n=== 3. PANIER MÉDIAN PAR PROFIL ===")
print(ca.groupby("segment_rfm")["montant_commande"].median().round(1).to_string())