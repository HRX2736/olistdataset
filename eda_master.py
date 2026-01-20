import pandas as pd
import os

def main():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    master_path = os.path.join(BASE_DIR, "outputs", "master_olist.csv")

    df = pd.read_csv(master_path)

    print("\n✅ MASTER DATASET LOADED!")
    print("Shape:", df.shape)

    # 1) Basic info
    print("\n✅ Columns:")
    print(df.columns)

    # 2) Missing values
    print("\n✅ Missing Values (Top 15):")
    print(df.isnull().sum().sort_values(ascending=False).head(15))

    # 3) Duplicate rows
    print("\n✅ Duplicate rows:", df.duplicated().sum())

    # 4) Check unique orders
    if "order_id" in df.columns:
        print("\n✅ Total unique orders:", df["order_id"].nunique())

    # 5) Revenue metrics
    if "price" in df.columns:
        print("\n✅ Revenue Summary:")
        print("Total Revenue:", df["price"].sum())
        print("Average Price:", df["price"].mean())
        print("Max Price:", df["price"].max())

    # 6) Review score distribution
    if "review_score" in df.columns:
        print("\n✅ Review Score Counts:")
        print(df["review_score"].value_counts(dropna=False).sort_index())

    print("\n✅ EDA COMPLETE!")

if __name__ == "__main__":
    main()
