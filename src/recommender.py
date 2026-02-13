import numpy as np
from difflib import get_close_matches
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .nlp_utils import get_stopwords, clean_text

class ZomatoRecommender:
    def __init__(self, max_features=8000, ngram_range=(1,2), min_df=2):
        self.vectorizer = TfidfVectorizer(max_features=max_features, ngram_range=ngram_range, min_df=min_df)
        self.cosine_sim = None
        self.restaurants = None
        self.name_to_index = None
        self.stopwords_set, self.lemmatizer = get_stopwords()

    def fit(self, restaurants_df):
        self.restaurants = restaurants_df.copy()
        self.restaurants["reviews_clean"] = self.restaurants["all_reviews"].fillna("").apply(
            lambda x: clean_text(x, self.stopwords_set, self.lemmatizer)
        )

        X = self.vectorizer.fit_transform(self.restaurants["reviews_clean"])
        self.cosine_sim = cosine_similarity(X, X)
        self.name_to_index = {n:i for i, n in enumerate(self.restaurants["Name"])}

    def _resolve_name(self, user_input: str):
        user_input = str(user_input).strip()
        if user_input in self.name_to_index:
            return user_input
        matches = get_close_matches(user_input, list(self.name_to_index.keys()), n=3, cutoff=0.6)
        return matches[0] if matches else None

    def recommend_similar(self, restaurant_name: str, top_n=10, min_rating=None, max_cost=None, cuisine_contains=None, rating_weight=0.25):
        name = self._resolve_name(restaurant_name)
        if not name:
            raise ValueError(f"Restaurant '{restaurant_name}' not found.")
        idx = self.name_to_index[name]

        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = [x for x in sim_scores if x[0] != idx]

        recs = self.restaurants.iloc[[i for i,_ in sim_scores]].copy()
        recs["similarity"] = [s for _, s in sim_scores]

        if min_rating is not None:
            recs = recs[recs["avg_rating"].fillna(0) >= min_rating]
        if max_cost is not None:
            recs = recs[recs["Cost_clean"].fillna(10**9) <= max_cost]
        if cuisine_contains:
            c = cuisine_contains.strip().lower()
            recs = recs[recs["Cuisines"].str.lower().str.contains(c, na=False)]

        recs["avg_rating_filled"] = recs["avg_rating"].fillna(recs["avg_rating"].median())
        recs["combined_score"] = (1 - rating_weight) * recs["similarity"] + rating_weight * (recs["avg_rating_filled"] / 5.0)

        cols = ["Name", "Cuisines", "Cost_clean", "avg_rating", "review_count", "similarity", "combined_score"]
        return recs.sort_values("combined_score", ascending=False)[cols].head(top_n), name

    def recommend_by_preferences(self, cuisine=None, max_cost=None, min_rating=None, top_n=10):
        df = self.restaurants.copy()
        if cuisine:
            c = cuisine.strip().lower()
            df = df[df["Cuisines"].str.lower().str.contains(c, na=False)]
        if max_cost is not None:
            df = df[df["Cost_clean"].fillna(10**9) <= max_cost]
        if min_rating is not None:
            df = df[df["avg_rating"].fillna(0) >= min_rating]

        df["avg_rating_filled"] = df["avg_rating"].fillna(0)
        df["score"] = df["avg_rating_filled"] + 0.15 * np.log1p(df["review_count"])
        return df.sort_values(["score", "review_count"], ascending=False)[
            ["Name", "Cuisines", "Cost_clean", "avg_rating", "review_count", "score"]
        ].head(top_n)
