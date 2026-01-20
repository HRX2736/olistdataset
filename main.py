import pandas as pd
import os

def check_all_files_loaded():
    # ✅ Auto-detect folder of this Python file (main.py)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    RAW_DATA_PATH = BASE_DIR  # CSVs are in the same folder as main.py

    FILES = {
        "customers": "olist_customers_dataset.csv",
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "products": "olist_products_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv"
    }

    print("\n✅ BASE DIR:", BASE_DIR)
    print("✅ RAW DATA PATH:", RAW_DATA_PATH)

    # 1) Check folder exists
    if not os.path.exists(RAW_DATA_PATH):
        print("❌ RAW folder not found!")
        return

    print("✅ RAW folder found!")

    loaded_data = {}

    print("\n" + "=" * 60)
    print("✅ STARTING LOAD CHECK FOR ALL TABLES")
    print("=" * 60)

    # 2) Load each file safely
    for table_name, filename in FILES.items():
        file_path = os.path.join(RAW_DATA_PATH, filename)

        print("\n" + "-" * 60)
        print(f"📌 Table: {table_name}")
        print(f"📄 File: {filename}")

        if not os.path.exists(file_path):
            print(f"❌ Missing file: {filename}")
            continue

        try:
            df = pd.read_csv(file_path)
            loaded_data[table_name] = df

            print(f"✅ Loaded successfully: {table_name}")
            print(f"✅ Shape: {df.shape}")
            print("✅ Columns:", list(df.columns))
            print("✅ Sample rows:")
            print(df.head(2))

        except Exception as e:
            print(f"❌ FAILED to load {filename}")
            print("Error:", e)

    print("\n" + "=" * 60)
    print("✅ SUMMARY (Loaded tables)")
    print("=" * 60)

    for name, df in loaded_data.items():
        print(f"{name}: {df.shape}")

    print("\n✅ CHECK COMPLETE!")

if __name__ == "__main__":
    check_all_files_loaded()
import pandas as pd
import os

def load_tables(raw_path):
    files = {
        "customers": "olist_customers_dataset.csv",
        "orders": "olist_orders_dataset.csv",
        "order_items": "olist_order_items_dataset.csv",
        "payments": "olist_order_payments_dataset.csv",
        "products": "olist_products_dataset.csv",
        "reviews": "olist_order_reviews_dataset.csv"
    }

    data = {}

    for name, file in files.items():
        full_path = os.path.join(raw_path, file)
        data[name] = pd.read_csv(full_path)
        print(f"✅ Loaded {name}: {data[name].shape}")

    return data


def missing_values_report(df, table_name):
    nulls = df.isnull().sum()
    nulls = nulls[nulls > 0].sort_values(ascending=False)

    print("\n" + "=" * 60)
    print(f"📌 MISSING VALUES REPORT: {table_name}")
    print("=" * 60)

    if len(nulls) == 0:
        print("✅ No missing values found 🎉")
    else:
        print(nulls)


def clean_customers(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["customer_id", "customer_unique_id"])
    return df


def clean_orders(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "customer_id"])

    # convert timestamps
    date_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


def clean_order_items(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "order_item_id", "product_id", "seller_id"])

    # price must exist
    if "price" in df.columns:
        df = df.dropna(subset=["price"])

    return df


def clean_payments(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "payment_type", "payment_value"])

    # fill payment installments if missing
    if "payment_installments" in df.columns:
        df["payment_installments"] = df["payment_installments"].fillna(1)

    return df


def clean_products(df):
    df = df.drop_duplicates()
    df = df.dropna(subset=["product_id"])

    # fill category missing
    if "product_category_name" in df.columns:
        df["product_category_name"] = df["product_category_name"].fillna("unknown")

    return df


def clean_reviews(df):
    df = df.drop_duplicates()

    # keep only important keys
    df = df.dropna(subset=["review_id", "order_id", "review_score"])

    # convert date columns if present
    date_cols = [
        "review_creation_date",
        "review_answer_timestamp"
    ]
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    return df


def save_cleaned_tables(cleaned_path, data_dict):
    os.makedirs(cleaned_path, exist_ok=True)

    for name, df in data_dict.items():
        file_name = f"{name}_cleaned.csv"
        full_path = os.path.join(cleaned_path, file_name)
        df.to_csv(full_path, index=False)
        print(f"✅ Saved cleaned file: {file_name}")


def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    RAW_DATA_PATH = BASE_DIR
    CLEANED_PATH = os.path.join(BASE_DIR, "cleaned")

    print("✅ RAW DATA PATH:", RAW_DATA_PATH)
    print("✅ CLEANED DATA PATH:", CLEANED_PATH)

    # Load
    data = load_tables(RAW_DATA_PATH)

    # Missing values report (Before cleaning)
    for name, df in data.items():
        missing_values_report(df, name)

    print("\n" + "=" * 60)
    print("✅ CLEANING STARTED")
    print("=" * 60)

    # Clean each table
    cleaned = {}
    cleaned["customers"] = clean_customers(data["customers"])
    cleaned["orders"] = clean_orders(data["orders"])
    cleaned["order_items"] = clean_order_items(data["order_items"])
    cleaned["payments"] = clean_payments(data["payments"])
    cleaned["products"] = clean_products(data["products"])
    cleaned["reviews"] = clean_reviews(data["reviews"])

    # Missing values report (After cleaning)
    for name, df in cleaned.items():
        missing_values_report(df, name)

    # Save cleaned files
    save_cleaned_tables(CLEANED_PATH, cleaned)

    print("\n✅ CLEANING COMPLETE! All cleaned files saved in /cleaned folder.")


if __name__ == "__main__":
    main()
