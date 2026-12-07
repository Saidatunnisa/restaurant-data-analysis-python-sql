# Restaurant Data Analysis — Integrated Pipeline (Python & SQL)

## 📌 Project Overview
An end-to-end food-delivery restaurant analytics project combining Exploratory Data Analysis (EDA) in Python with relational querying in SQL. The objective is to clean raw delivery records, analyze pricing, customer ratings, and delivery-time trends, and rank top-performing restaurants across cities and cuisines.

## 🔄 Pipeline Architecture & Workflow
1. **Data Cleaning & Preprocessing (Python — Pandas & NumPy)**:
   - Standardized inconsistent price formats, stripped text noise from ratings (e.g., `"4.2/5"` to float `4.2`), and converted delivery duration strings (`"35 mins"`) into numeric minutes.
   - Handled missing ratings/costs via median imputation and removed duplicate restaurant entries.
2. **Exploratory Data Analysis (Python)**:
   - Analyzed correlations between meal pricing, customer ratings, and delivery times.
   - Segmented restaurants into Budget, Mid-Range, and Premium pricing tiers.
3. **Structured Business Querying (SQL)**:
   - Loaded the cleaned dataset into a relational schema (`restaurants`, `orders`).
   - Used `JOIN`, `GROUP BY`, and Window Functions (`RANK() OVER (PARTITION BY city ORDER BY rating DESC)`) to rank top restaurants per city and compute average price by cuisine.

## 📊 Key Analytical Insights
- **Top Restaurants per City**: Ranked highest-rated restaurants within each city using `PARTITION BY city` while filtering out low-vote outliers.
- **Cuisine Pricing Trends**: Computed average meal costs across cuisines to compare affordable high-volume vs. premium segments.
- **Delivery Time vs. Rating**: Identified how delivery delays beyond 40 minutes correlate with lower customer ratings.

## 🛠️ Tech Stack
- **Python**: Pandas, NumPy
- **SQL**: MySQL / SQLite (Joins, Aggregations, CTEs, Window Functions `RANK`, `PARTITION BY`)
