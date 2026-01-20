import pandas as pd
import os
import matplotlib.pyplot as plt

def load_master():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "outputs", "master_olist.csv")
    df = pd.read_csv(path)
    return df

def convert_dates(df):
    # Convert date columns safely
    date_cols = [
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df

def revenue_by_month(df):
    # Needs order_purchase_timestamp + price
    df = df.dropna(subset=["order_purchase_timestamp", "price"]).copy()
    df["month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

    rev = df.groupby("month")["price"].sum().reset_index()

    plt.figure(figsize=(12, 6))
    plt.plot(rev["month"], rev["price"])
    plt.xticks(rotation=45)
    plt.title("Total Revenue by Month")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Price Sum)")
    plt.tight_layout()
    plt.show()

def top_categories_by_revenue(df):
    if "product_category_name" not in df.columns:
        print("❌ product_category_name not found")
        return

    df = df.dropna(subset=["product_category_name", "price"]).copy()

    top_cat = (
        df.groupby("product_category_name")["price"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))
    plt.bar(top_cat.index, top_cat.values)
    plt.xticks(rotation=60, ha="right")
    plt.title("Top 10 Product Categories by Revenue")
    plt.xlabel("Category")
    plt.ylabel("Revenue (Price Sum)")
    plt.tight_layout()
    plt.show()

def review_score_distribution(df):
    if "review_score" not in df.columns:
        print("❌ review_score not found")
        return

    scores = df["review_score"].dropna().astype(int)
    counts = scores.value_counts().sort_index()

    plt.figure(figsize=(8, 5))
    plt.bar(counts.index.astype(str), counts.values)
    plt.title("Review Score Distribution")
    plt.xlabel("Review Score")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

def payment_type_share(df):
    if "payment_type" not in df.columns:
        print("❌ payment_type not found")
        return

    pay = df["payment_type"].dropna().value_counts()

    plt.figure(figsize=(10, 5))
    plt.bar(pay.index, pay.values)
    plt.xticks(rotation=45, ha="right")
    plt.title("Payment Type Count")
    plt.xlabel("Payment Type")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

def delivery_delay_distribution(df):
    needed = ["order_delivered_customer_date", "order_estimated_delivery_date"]
    for col in needed:
        if col not in df.columns:
            print(f"❌ {col} not found")
            return

    df = df.dropna(subset=needed).copy()
    df["delivery_delay_days"] = (df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]).dt.days

    plt.figure(figsize=(10, 5))
    plt.hist(df["delivery_delay_days"], bins=30)
    plt.title("Delivery Delay Days Distribution")
    plt.xlabel("Delay Days (Delivered - Estimated)")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.show()

def main():
    df = load_master()
    df = convert_dates(df)

    print("✅ Master loaded:", df.shape)

    revenue_by_month(df)
    top_categories_by_revenue(df)
    review_score_distribution(df)
    payment_type_share(df)
    delivery_delay_distribution(df)

    print("✅ Dashboard charts generated successfully!")

if __name__ == "__main__":
    main()
