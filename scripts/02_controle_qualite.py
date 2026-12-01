import pandas as pd

df = pd.read_csv("data/ecommerce_orders_dataset.csv", parse_dates=["Order_Date"])

print("Dimensions :", df.shape)
print("\nTypes :\n", df.dtypes)
print("\nValeurs manquantes :", df.isna().sum().sum())
print("Doublons (lignes) :", df.duplicated().sum())
print("Doublons Order_ID :", df["Order_ID"].duplicated().sum())

print("\nPériode :", df["Order_Date"].min(), "->", df["Order_Date"].max())

print("\nStatistiques des variables numériques :")
print(df.describe().T.round(2).to_string())

# Cohérence du montant final
calc = df["Unit_Price"] * df["Quantity"] - df["Discount_Amount"] + df["Shipping_Cost"] + df["Tax_Amount"]
ecart = (calc - df["Order_Amount"]).abs()
print("\nOrder_Amount différent du calcul (écart > 1) :", (ecart > 1).sum(), "lignes")

# Cohérence du profit
print("Profit négatif :", (df["Profit_Amount"] < 0).sum(), "lignes")
print("Délais de livraison < 0 :", (df["Delivery_Days"] < 0).sum())
print("Notes hors 1-5 :", (~df["Review_Rating"].between(1, 5)).sum())

# Variables catégorielles
for col in ["Order_Status", "Returned", "Coupon_Used", "Payment_Method",
            "Traffic_Source", "Shipping_Method", "Customer_Segment",
            "Product_Category", "Country"]:
    print(f"\n--- {col} ---")
    print(df[col].value_counts(dropna=False).head(10))