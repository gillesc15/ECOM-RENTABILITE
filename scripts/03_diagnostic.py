import pandas as pd

df = pd.read_csv("data/ecommerce_orders_dataset.csv", parse_dates=["Order_Date"])

# 1. Commandes datées dans le futur
aujourdhui = pd.Timestamp("2026-11-26")
print("1. Commandes après le 26/11/2026 :", (df["Order_Date"] > aujourdhui).sum())

# 2. Statut et retour : même information ?
print("\n2. Statut x Retour")
print(pd.crosstab(df["Order_Status"], df["Returned"]))

# 3. Délai et note selon le statut
print("\n3. Délai et note par statut")
print(df.groupby("Order_Status")[["Delivery_Days", "Review_Rating"]].agg(["mean", "min", "max"]).round(2))

# 4. Combien de commandes par client ?
cmd = df.groupby("Customer_ID").size()
print("\n4. Clients uniques :", cmd.shape[0])
print(cmd.describe().round(2))
print("Part des clients avec plus d'une commande :", round((cmd > 1).mean() * 100, 1), "%")

# 5. La valeur vie client est-elle fixe pour un même client ?
nb_valeurs = df.groupby("Customer_ID")["Customer_Lifetime_Value"].nunique()
print("\n5. Clients avec plusieurs CLV différentes :", (nb_valeurs > 1).sum())

# 6. Valeurs plafonnées de la CLV
print("\n6. CLV = 50000 :", (df["Customer_Lifetime_Value"] == 50000).sum(),
      "| CLV = 20 :", (df["Customer_Lifetime_Value"] == 20).sum())

# 7. La marge dépend-elle de la remise ?
print("\n7. Marge moyenne par remise")
print(df.groupby("Discount_Percent")["Profit_Margin_Percent"].mean().round(2))

# 8. Définition de High_Value_Order
print("\n8. High_Value_Order : montants min et max")
print(df.groupby("High_Value_Order")["Order_Amount"].agg(["count", "min", "max"]).round(2))