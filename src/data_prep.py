import pandas as pd
import numpy as np
import re
from urllib.parse import urlparse

def load_data(meta_path: str, reviews_path: str):
    meta = pd.read_csv(meta_path)
    reviews = pd.read_csv(reviews_path)
    return meta, reviews

def clean_metadata(meta: pd.DataFrame) -> pd.DataFrame:
    meta = meta.copy()
    meta["Name"] = meta["Name"].astype(str).str.strip()

    meta["Cost_clean"] = (
        meta["Cost"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.extract(r"(\d+)", expand=False)
    )
    meta["Cost_clean"] = pd.to_numeric(meta["Cost_clean"], errors="coerce")

    meta["Cuisines"] = meta["Cuisines"].fillna("").astype(str)
    meta["cuisine_list"] = meta["Cuisines"].apply(lambda x: [c.strip() for c in x.split(",") if c.strip()])

    meta = meta.drop_duplicates(subset=["Name"])
    return meta

def clean_reviews(reviews: pd.DataFrame) -> pd.DataFrame:
    reviews = reviews.copy()
    reviews["Restaurant"] = reviews["Restaurant"].astype(str).str.strip()
    reviews["Review"] = reviews["Review"].fillna("").astype(str)
    reviews["Rating_clean"] = pd.to_numeric(reviews["Rating"], errors="coerce")
    reviews["Time_clean"] = pd.to_datetime(reviews["Time"], errors="coerce")

    reviews = reviews.drop_duplicates(subset=["Restaurant", "Reviewer", "Review", "Time"])
    return reviews

def parse_city_locality(zomato_url: str):
    if pd.isna(zomato_url):
        return pd.Series({"city": np.nan, "locality": np.nan})
    try:
        path = urlparse(zomato_url).path.strip("/").split("/")
        city = path[0] if len(path) > 0 else np.nan
        slug = path[1] if len(path) > 1 else ""
        locality = slug.split("-")[-1] if slug else np.nan
        return pd.Series({"city": city, "locality": locality})
    except Exception:
        return pd.Series({"city": np.nan, "locality": np.nan})

def build_restaurant_table(meta: pd.DataFrame, reviews: pd.DataFrame) -> pd.DataFrame:
    agg = (
        reviews
        .groupby("Restaurant")
        .agg(
            avg_rating=("Rating_clean", "mean"),
            review_count=("Review", "count"),
            all_reviews=("Review", lambda x: " ".join(x))
        )
        .reset_index()
        .rename(columns={"Restaurant":"Name"})
    )

    restaurants = meta.merge(agg, on="Name", how="left")
    restaurants["review_count"] = restaurants["review_count"].fillna(0).astype(int)
    restaurants["all_reviews"] = restaurants["all_reviews"].fillna("")

    # city/locality from URL (best-effort)
    restaurants[["city", "locality"]] = restaurants["Links"].apply(parse_city_locality)
    return restaurants
