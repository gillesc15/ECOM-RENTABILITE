import pandas as pd

df = pd.read_csv("data/commandes_propres_fr.csv", parse_dates=["date_commande"])
rfm = pd.read_csv("data/clients_rfm.csv", parse_dates=["derniere_commande"])

oui_non = {"Yes": "Oui", "No": "Non"}
traductions = {
    "statut_commande": {"Delivered": "Livrée", "Shipped": "Expédiée", "Returned": "Retournée",
                        "Processing": "En préparation", "Cancelled": "Annulée"},
    "categorie_produit": {"Electronics": "Électronique", "Fashion": "Mode",
                          "Home & Kitchen": "Maison et cuisine", "Beauty": "Beauté",
                          "Sports": "Sport", "Groceries": "Épicerie", "Books": "Livres",
                          "Toys": "Jouets"},
    "mode_paiement": {"Credit Card": "Carte de crédit", "Debit Card": "Carte de débit",
                      "Bank Transfer": "Virement bancaire", "Wallet": "Portefeuille électronique",
                      "Cash on Delivery": "Paiement à la livraison"},
    "source_trafic": {"Organic Search": "Recherche naturelle", "Social Media": "Réseaux sociaux",
                      "Paid Ads": "Publicité payante", "Referral": "Site référent",
                      "Email": "E-mail"},
    "mode_livraison": {"Same Day": "Le jour même", "Pickup": "Retrait"},
    "segment_client": {"New": "Nouveau", "Returning": "Récurrent", "Loyal": "Fidèle"},
    "type_appareil": {"Desktop": "Ordinateur", "Tablet": "Tablette"},
    "pays": {"United Kingdom": "Royaume-Uni", "United States": "États-Unis",
             "Australia": "Australie", "Saudi Arabia": "Arabie saoudite", "India": "Inde",
             "UAE": "Émirats arabes unis", "Germany": "Allemagne"},
    "region_entrepot": {"Central": "Centre", "East": "Est", "North": "Nord",
                        "South": "Sud", "West": "Ouest"},
    "genre_client": {"Male": "Homme", "Female": "Femme", "Other": "Autre"},
    "jour_semaine": {"Monday": "Lundi", "Tuesday": "Mardi", "Wednesday": "Mercredi",
                     "Thursday": "Jeudi", "Friday": "Vendredi", "Saturday": "Samedi",
                     "Sunday": "Dimanche"},
    "saison": {"Winter": "Hiver", "Spring": "Printemps", "Summer": "Été",
               "Fall": "Automne", "Autumn": "Automne"},
}
for col in ["retourne", "coupon_utilise", "periode_fetes", "commande_haute_valeur"]:
    traductions[col] = oui_non

for col, mapping in traductions.items():
    df[col] = df[col].replace(mapping)

# Ajouter le profil RFM de chaque client à ses commandes
df = df.merge(rfm[["id_client", "segment_rfm"]], on="id_client", how="left")
df["segment_rfm"] = df["segment_rfm"].fillna("Sans commande valide")

# Fichier clients
rfm = rfm.rename(columns={"R": "score_recence", "F": "score_frequence", "M": "score_montant"})

# Contrôle : colonnes texte non traduites (peu de valeurs distinctes)
print("=== COLONNES NON TRADUITES (valeurs distinctes) ===")
for col in df.columns:
    est_texte = not pd.api.types.is_numeric_dtype(df[col]) and not pd.api.types.is_datetime64_any_dtype(df[col])
    if est_texte and col not in traductions and df[col].nunique() <= 12:
        print(f"{col} : {sorted(df[col].dropna().unique())}")

# Contrôle : valeurs des colonnes traduites
print("\n=== VALEURS APRÈS TRADUCTION ===")
for col in ["statut_commande", "categorie_produit", "mode_paiement", "source_trafic",
            "mode_livraison", "segment_client", "type_appareil", "genre_client",
            "jour_semaine", "saison", "periode_fetes"]:
    print(f"{col} : {sorted(df[col].dropna().unique())}")

# Export
df.to_csv("data/commandes_powerbi.csv", index=False, encoding="utf-8-sig")
rfm.to_csv("data/clients_powerbi.csv", index=False, encoding="utf-8-sig")
print("\ncommandes_powerbi :", df.shape, "| clients_powerbi :", rfm.shape)
print("Commandes sans profil RFM :", (df["segment_rfm"] == "Sans commande valide").sum())