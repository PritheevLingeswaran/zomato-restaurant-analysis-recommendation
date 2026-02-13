from pathlib import Path
import sqlite3
from src.data_prep import load_data, clean_metadata, clean_reviews, build_restaurant_table

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "data" / "Zomato Restaurant names and Metadata.csv"
REV  = ROOT / "data" / "Zomato Restaurant reviews.csv"
OUT_DB = ROOT / "outputs" / "zomato.db"

def main():
    meta, reviews = load_data(str(META), str(REV))
    meta = clean_metadata(meta)
    reviews = clean_reviews(reviews)
    restaurants = build_restaurant_table(meta, reviews)

    conn = sqlite3.connect(str(OUT_DB))
    restaurants.to_sql("restaurants", conn, if_exists="replace", index=False)
    reviews.to_sql("reviews", conn, if_exists="replace", index=False)
    conn.commit()
    conn.close()

    print(f"✅ SQLite DB created at: {OUT_DB}")

if __name__ == "__main__":
    main()
