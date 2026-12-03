# Swiggy Food Delivery Data Analysis

**Student:** Mokshil Shah | **Tools used:** Python (Pandas, NumPy, Matplotlib, Seaborn) and Power BI

## 1. Project overview
SapphireIQ was asked to help Swiggy understand customer ordering habits, restaurant and city performance, delivery efficiency and customer satisfaction. This project cleans the order data, runs exploratory data analysis in Python, and presents a Power BI dashboard for Swiggy management with insights and recommendations.

## 2. Dataset
- 15,000 orders x 15 columns, covering 1 Jan 2025 to 31 Dec 2025 (365 days), 10 cities, 40 restaurants and 10 food categories.
- Columns: Order_ID, Customer_ID, City, Restaurant_Name, Food_Category, Order_Date, Order_Time, Order_Value, Delivery_Time, Rating, Payment_Method, Order_Status, Distance_km, Discount, Delivery_Fee.
- The brief asked for: order and customer patterns, relationships between order value, delivery time and ratings, comparison of cities/categories/restaurants, and ordering trends with recommendations.

## 3. Data preparation
- Checks done: 0 missing values, 0 duplicate rows, 0 duplicate Order_IDs; dates parsed to datetime and the date range matches the original file.
- Fields I created: Hour, Month, Day (day of week), Time_Slot (Morning / Lunch / Evening / Dinner / Late Night), Delivery_Band (<=30, 31-45, 46-60, 60+ min).
- Cancelled (4.6%) and Returned (1.5%) orders: kept in the dataset for order-count and behaviour analysis, and reported separately. Together they are about 6.0% of order value (about Rs 5.5 lakh of Rs 91.8 lakh), so they are shown as lost revenue rather than removed.
- The original CSV is untouched in `data/`; the cleaned copy is `data/cleaned_data.csv`.

## 4. KPI definitions
- Total Order Value = SUM(Order_Value) = Rs 91.79 lakh (about Rs 0.92 Cr)
- Average Order Value = SUM(Order_Value) / COUNT(Order_ID) = Rs 611.92
- Average Delivery Time = AVERAGE(Delivery_Time) = 43.2 min
- Average Rating = AVERAGE(Rating) = 3.99 / 5
- Cancellation Rate % = Cancelled orders / Total orders = 4.6%
- Return Rate % = Returned orders / Total orders = 1.5%

## 5. Dashboard preview
![Dashboard](screenshots/dashboard.png)

Working file: `dashboard/Swiggy_Dashboard.pbix`. Python charts are in `charts/`.

## 6. Key findings
1. **Delivery time drives satisfaction.** Orders delivered in 30 min or less average a 4.21 rating, versus 3.65 for orders taking over 60 min (correlation of rating with delivery time: -0.39). 13.3% of orders take over 60 min.
2. **Distance is the root cause of slow delivery.** Distance and delivery time correlate at 0.84, and delivery fee follows distance (0.93). Order value has no relationship with delivery time (0.00), so bigger orders are not slower.
3. **Demand peaks at dinner.** 7 pm to 10 pm accounts for 44.8% of orders, with the single busiest hour at 8 pm (1,886 orders). Days of the week are flat (Tuesday highest at 2,207, Friday lowest at 2,080).
4. **North Indian and Biryani lead.** North Indian is 16.0% of orders and Biryani 13.2%; North Indian is the top category in 9 of 10 cities (Delhi is the exception, led by Biryani). Top restaurant is Punjabi Tadka (4.2% of orders).
5. **UPI dominates payments** at 41.8%, followed by credit card (22.0%); cash is 12.0%. Cities are evenly spread (9.7% to 10.5% of orders each), and ratings and order values barely differ between cities or categories.

## 7. Recommendations
1. Cut long deliveries by matching restaurants to nearer delivery partners and limiting very long-distance orders, because rating falls steadily as delivery time rises and 39.5% of orders already take over 45 min.
2. Schedule more delivery partners between 7 pm and 10 pm and push offers at lunch (12-3 pm) and late morning to spread demand, since the dinner peak carries almost half of all orders.
3. Reduce cancellations (4.6%) with clearer ETAs at checkout and restaurant confirmation checks, and track returns by restaurant; the Rs 5.5 lakh lost is the size of the prize.

## 8. How to use the dashboard
[Describe your Power BI slicers here, for example city, food category, payment method and month, and what each filters.]

## 9. Limitations
- One year of data only, so seasonality across years cannot be tested.
- No customer demographics, restaurant cost or profit data, so margin and customer lifetime value are not covered.
- Ratings exist for every order including cancelled ones, which may not reflect real customer feedback.
- Correlation does not prove cause.

## Repository structure
```
data/        Swiggy_Food_Delivery_Data_Analysis.csv (original), cleaned_data.csv
notebooks/   swiggy_eda.py (full cleaning + EDA)
charts/      13 charts exported from the Python analysis
dashboard/   Swiggy_Dashboard.pbix
screenshots/ dashboard.png, dashboard.pdf
```
Run the analysis with `pip install -r requirements.txt` then `python notebooks/swiggy_eda.py`.
