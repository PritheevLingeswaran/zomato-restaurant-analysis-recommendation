from pathlib import Path
from src.data_prep import load_data, clean_metadata, clean_reviews, build_restaurant_table
from src.recommender import ZomatoRecommender

ROOT = Path(__file__).resolve().parents[1]

META = ROOT / "data" / "Zomato Restaurant names and Metadata.csv"
REV  = ROOT / "data" / "Zomato Restaurant reviews.csv"

def main():
    meta, reviews = load_data(str(META), str(REV))
    meta = clean_metadata(meta)
    reviews = clean_reviews(reviews)
    restaurants = build_restaurant_table(meta, reviews)

    rec = ZomatoRecommender()
    rec.fit(restaurants)

    # Pick a sample restaurant
    query = restaurants["Name"].iloc[0]
    out, used = rec.recommend_similar(query, top_n=10, min_rating=3.5)

    print(f"\nQuery restaurant: {used}\n")
    print(out.to_string(index=False))

    print("\nPreference-based recommendation (cuisine='biryani', max_cost=1000, min_rating=3.8):\n")
    out2 = rec.recommend_by_preferences(cuisine="biryani", max_cost=1000, min_rating=3.8, top_n=10)
    print(out2.to_string(index=False))

if __name__ == "__main__":
    main()
