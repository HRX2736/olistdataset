import pandas as pd
import os

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    CLEANED_DIR = os.path.join(BASE_DIR, "cleaned")
    OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Load cleaned files
    customers = pd.read_csv(os.path.join(CLEANED_DIR, "customers_cleaned.csv"))
    orders = pd.read_csv(os.path.join(CLEANED_DIR, "orders_cleaned.csv"))
    items = pd.read_csv(os.path.join(CLEANED_DIR, "order_items_cleaned.csv"))
    payments = pd.read_csv(os.path.join(CLEANED_DIR, "payments_cleaned.csv"))
    products = pd.read_csv(os.path.join(CLEANED_DIR, "products_cleaned.csv"))
    reviews = pd.read_csv(os.path.join(CLEANED_DIR, "reviews_cleaned.csv"))

    print("✅ Loaded cleaned tables!")

    # ✅ 1) orders + customers
    df = orders.merge(customers, on="customer_id", how="left")
    print("✅ After orders + customers:", df.shape)

    # ✅ 2) + order_items
    df = df.merge(items, on="order_id", how="left")
    print("✅ After + order_items:", df.shape)

    # ✅ 3) + products
    df = df.merge(products, on="product_id", how="left")
    print("✅ After + products:", df.shape)

    # ✅ 4) + payments
    df = df.merge(payments, on="order_id", how="left")
    print("✅ After + payments:", df.shape)

    # ✅ 5) + reviews
    df = df.merge(reviews, on="order_id", how="left")
    print("✅ After + reviews:", df.shape)

    # Save master dataset
    output_path = os.path.join(OUTPUT_DIR, "master_olist.csv")
    df.to_csv(output_path, index=False)

    print("\n✅ MASTER DATASET CREATED!")
    print("📄 Saved to:", output_path)
    print("✅ Final Shape:", df.shape)
    print(df.head(3))

if __name__ == "__main__":
    main()
