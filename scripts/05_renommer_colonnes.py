import pandas as pd

df = pd.read_csv("data/commandes_propres.csv")

noms_fr = {
    "Order_ID": "id_commande", "Customer_ID": "id_client", "Order_Date": "date_commande",
    "Year": "annee", "Month": "mois", "Day": "jour", "Day_Of_Week": "jour_semaine",
    "Quarter": "trimestre", "Customer_Age": "age_client", "Customer_Gender": "genre_client",
    "Country": "pays", "City": "ville", "Customer_Segment": "segment_client",
    "Product_ID": "id_produit", "Product_Category": "categorie_produit",
    "Product_Subcategory": "sous_categorie_produit", "Brand": "marque",
    "Unit_Price": "prix_unitaire", "Quantity": "quantite",
    "Discount_Percent": "remise_pct", "Discount_Amount": "montant_remise",
    "Coupon_Used": "coupon_utilise", "Shipping_Cost": "frais_livraison",
    "Tax_Amount": "montant_taxe", "Order_Amount": "montant_commande",
    "Payment_Method": "mode_paiement", "Device_Type": "type_appareil",
    "Traffic_Source": "source_trafic", "Membership_Status": "statut_membre",
    "Shipping_Method": "mode_livraison", "Warehouse_Region": "region_entrepot",
    "Delivery_Days": "delai_livraison_jours", "Order_Status": "statut_commande",
    "Returned": "retourne", "Review_Rating": "note_avis",
    "Profit_Margin_Percent": "marge_pct", "Profit_Amount": "montant_profit",
    "Season": "saison", "Holiday_Season": "periode_fetes",
    "High_Value_Order": "commande_haute_valeur",
    # colonnes créées au nettoyage
    "Delivery_Days_Valid": "delai_livraison_valide", "Review_Rating_Valid": "note_avis_valide",
    "Returned_Flag": "retour_indicateur", "Counts_Revenue": "compte_dans_ca",
    "Gross_Amount": "montant_brut", "Year_Month": "annee_mois", "Age_Group": "tranche_age",
}

# Vérification : toutes les colonnes ont-elles un équivalent ?
oubliees = [c for c in df.columns if c not in noms_fr]
print("Colonnes sans traduction :", oubliees)

df = df.rename(columns=noms_fr)
df.to_csv("data/commandes_propres_fr.csv", index=False)

print("Colonnes finales :")
print(list(df.columns))
print("Dimensions :", df.shape)