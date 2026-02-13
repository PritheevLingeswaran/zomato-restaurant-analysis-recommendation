-- 1) Top 10 restaurants by average rating (min 50 reviews)
SELECT Name, avg_rating, review_count, Cost_clean, Cuisines
FROM restaurants
WHERE review_count >= 50
ORDER BY avg_rating DESC
LIMIT 10;

-- 2) Most common cuisines (requires you to explode cuisines in python OR store a cuisines table)
-- For quick DBMS submission, you can store cuisines in a separate table later.

-- 3) Cost bucket distribution
SELECT
  CASE
    WHEN Cost_clean < 500 THEN '<500'
    WHEN Cost_clean BETWEEN 500 AND 999 THEN '500-999'
    WHEN Cost_clean BETWEEN 1000 AND 1499 THEN '1000-1499'
    ELSE '1500+'
  END AS cost_bucket,
  COUNT(*) AS restaurant_count
FROM restaurants
GROUP BY cost_bucket
ORDER BY restaurant_count DESC;

-- 4) Restaurants with most reviews
SELECT Name, review_count, avg_rating
FROM restaurants
ORDER BY review_count DESC
LIMIT 10;

-- 5) Average rating by locality (from URL parsing)
SELECT locality, AVG(avg_rating) AS avg_locality_rating, COUNT(*) AS restaurant_count
FROM restaurants
WHERE locality IS NOT NULL
GROUP BY locality
ORDER BY restaurant_count DESC;

-- 6) Review count stats
SELECT
  MIN(review_count) AS min_reviews,
  MAX(review_count) AS max_reviews,
  AVG(review_count) AS avg_reviews
FROM restaurants;
