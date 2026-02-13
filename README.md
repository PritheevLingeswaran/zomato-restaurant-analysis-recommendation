# Zomato Restaurant Analysis and Recommendation System

This is a complete beginner-friendly end-to-end ML project using Zomato restaurant metadata + reviews.

## What you get
- ✅ Data cleaning + merging (2 CSVs)
- ✅ EDA (top restaurants, cuisines, cost vs rating, locality distribution)
- ✅ NLP on reviews (lowercase, stopwords, lemmatization)
- ✅ TF-IDF + cosine similarity recommendation system
- ✅ Preference-based recommendations (cuisine + budget + rating)
- ✅ Optional K-Means clustering on TF-IDF vectors
- ✅ SQLite database creation + sample SQL queries (DBMS angle)

## Project Structure
```
zomato-restaurant-analysis-reco/
  data/                      # raw CSVs
  notebooks/                 # main Jupyter notebook
  src/                       # reusable python modules
  scripts/                   # runnable scripts
  sql/                       # sample SQL queries
  outputs/                   # sqlite db and model artifacts
  docs/                      # short writeups
```

## 1) Setup
### Option A: Run in Jupyter Notebook (recommended)
1. Create environment:
   - Windows:
     `python -m venv .venv`
     `.venv\Scripts\activate`
   - Mac/Linux:
     `python3 -m venv .venv`
     `source .venv/bin/activate`

2. Install packages:
   `pip install -r requirements.txt`

3. Start Jupyter:
   `jupyter notebook`

4. Open:
   `notebooks/Zomato_Restaurant_Analysis_and_Recommendation.ipynb`

### Option B: Run scripts
After installing requirements:
- Build SQLite DB:
  `python scripts/build_sqlite_db.py`

- Run recommendation demo:
  `python scripts/run_recommender_demo.py`

## 2) Notes (important)
- The metadata CSV does NOT include explicit city columns.
  We extract city/locality from the Zomato URL in `Links` for demonstration.
- Restaurant ratings are computed from the reviews CSV (average of numeric ratings).
  Non-numeric ratings like "Like" are ignored.

## 3) Deliverables for submission
- Notebook: `notebooks/Zomato_Restaurant_Analysis_and_Recommendation.ipynb`
- SQLite DB: `outputs/zomato.db` (created by script)
- SQL queries: `sql/queries.sql`
