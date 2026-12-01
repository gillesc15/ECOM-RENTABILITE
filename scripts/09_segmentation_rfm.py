import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("graphiques", exist_ok=True)
df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])
ca = df[df["compte_dans_ca"]].copy()
date_ref = pd.Timestamp("2026-11-26")

# --- 1. Une ligne par client ---
clients = ca.groupby("id_client").agg(
    derniere_commande=("date_commande", "max"),
    frequence=("id_commande", "count"),
    montant=("montant_commande", "sum"),
    profit=("montant_profit", "sum"),
)
clients["recence_jours"] = (date_ref - clients["derniere_commande"]).dt.days

print("=== 1. CLIENTS ===")
print("Clients actifs :", len(clients))
print("Clients à 1 seule commande (%) :", round((clients["frequence"] == 1).mean() * 100, 1))
print(clients[["recence_jours", "frequence", "montant"]].describe().round(1).to_string())

# --- 2. Scores de 1 à 5 ---
clients["R"] = pd.qcut(clients["recence_jours"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
clients["F"] = pd.qcut(clients["frequence"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
clients["M"] = pd.qcut(clients["montant"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)

# --- 3. Profils (l'ordre des règles compte : la première vraie gagne) ---
conditions = [
    (clients["R"] >= 4) & (clients["F"] >= 4),
    (clients["R"] <= 2) & (clients["F"] >= 4),
    (clients["F"] >= 4),
    (clients["R"] >= 4),
    (clients["R"] <= 2),
]
noms = ["Champions", "À risque", "Fidèles", "Récents à fidéliser", "Perdus"]
clients["segment_rfm"] = np.select(conditions, noms, default="Occasionnels")

# --- 4. Résumé par profil ---
resume = clients.groupby("segment_rfm").agg(
    Clients=("frequence", "count"),
    CA=("montant", "sum"),
    Profit=("profit", "sum"),
    Frequence_moy=("frequence", "mean"),
    Recence_moy_jours=("recence_jours", "mean"),
    Montant_moy=("montant", "mean"),
)
resume["Part_clients_%"] = resume["Clients"] / resume["Clients"].sum() * 100
resume["Part_CA_%"] = resume["CA"] / resume["CA"].sum() * 100
resume["Marge_%"] = resume["Profit"] / resume["CA"] * 100
print("\n=== 2. PROFILS RFM ===")
print(resume.sort_values("CA", ascending=False).round(1).to_string())

# --- 5. Concentration du CA (Pareto) ---
tri = clients["montant"].sort_values(ascending=False)
cum = tri.cumsum() / tri.sum()
print("\n=== 3. CONCENTRATION DU CA ===")
for part in [0.1, 0.2, 0.5]:
    n = int(len(tri) * part)
    print(f"Top {int(part * 100)} % des clients ({n}) -> {cum.iloc[n - 1] * 100:.1f} % du CA")

# --- 6. L'étiquette segment_client est-elle stable par client ? ---
nb = df.groupby("id_client")["segment_client"].nunique()
print("\n=== 4. SEGMENT_CLIENT ===")
print("Clients avec plusieurs valeurs de segment_client :", (nb > 1).sum(), "sur", len(nb))

# --- 7. Sauvegardes ---
clients.reset_index().to_csv("data/clients_rfm.csv", index=False)
resume["Part_CA_%"].sort_values().plot(kind="barh", figsize=(7, 4), title="Part du CA par profil RFM (%)")
plt.tight_layout()
plt.savefig("graphiques/13_rfm.png", dpi=120)
plt.close()
print("\nFichier : data/clients_rfm.csv | Graphique : graphiques/13_rfm.png")