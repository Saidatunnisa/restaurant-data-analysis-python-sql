-- ==========================================
-- 1. RELATIONAL SCHEMA (Restaurants & Orders)
-- ==========================================
CREATE TABLE restaurants (
    restaurant_id INT PRIMARY KEY,
    restaurant_name VARCHAR(100) NOT NULL,
    city VARCHAR(50),
    cuisine VARCHAR(50),
    avg_cost DECIMAL(10, 2),
    rating DECIMAL(3, 2),
    votes INT,
    delivery_time_mins INT,
    price_tier VARCHAR(20)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    restaurant_id INT,
    order_date DATE,
    order_amount DECIMAL(10, 2),
    FOREIGN KEY (restaurant_id) REFERENCES restaurants(restaurant_id)
);

-- ==========================================
-- 2. BUSINESS ANALYSIS QUERIES
-- ==========================================

-- Query 1: Top 3 Highest-Rated Restaurants per City
-- (Filtering low-vote outliers with votes >= 50 + RANK & PARTITION BY)
WITH ranked_restaurants AS (
    SELECT city,
           restaurant_name,
           cuisine,
           rating,
           votes,
           avg_cost,
           RANK() OVER (
               PARTITION BY city
               ORDER BY rating DESC, votes DESC
           ) AS city_rank
    FROM restaurants
    WHERE votes >= 50
)
SELECT city, restaurant_name, cuisine, rating, votes, avg_cost, city_rank
FROM ranked_restaurants
WHERE city_rank <= 3;

-- Query 2: Average Meal Price, Rating & Delivery Time by Cuisine
SELECT cuisine,
       COUNT(restaurant_id) AS total_restaurants,
       ROUND(AVG(avg_cost), 2) AS avg_cuisine_price,
       ROUND(AVG(rating), 2) AS avg_cuisine_rating,
       ROUND(AVG(delivery_time_mins), 1) AS avg_delivery_mins
FROM restaurants
GROUP BY cuisine
ORDER BY avg_cuisine_price DESC;

-- Query 3: Total Orders & Revenue per Restaurant (JOIN + GROUP BY)
SELECT r.city,
       r.restaurant_name,
       r.cuisine,
       r.price_tier,
       COUNT(o.order_id) AS total_orders,
       SUM(o.order_amount) AS total_revenue
FROM restaurants r
JOIN orders o ON r.restaurant_id = o.restaurant_id
GROUP BY r.city, r.restaurant_name, r.cuisine, r.price_tier
ORDER BY total_revenue DESC;
