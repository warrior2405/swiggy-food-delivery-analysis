"""Swiggy Food Delivery Data Analysis - cleaning + EDA (Pandas, NumPy, Matplotlib, Seaborn)."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "Swiggy_Food_Delivery_Data_Analysis.csv")
sns.set_theme(style="whitegrid")
(ROOT / "charts").mkdir(exist_ok=True)

# ---- 1. Data checks & cleaning ----
print("Shape:", df.shape)
print("Missing:", df.isna().sum().sum(), "| Duplicate rows:", df.duplicated().sum(),
      "| Duplicate Order_IDs:", df.Order_ID.duplicated().sum())
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Hour"] = pd.to_datetime(df["Order_Time"], format="%H:%M").dt.hour
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
df["Day"] = df["Order_Date"].dt.day_name()
df["Time_Slot"] = pd.cut(df.Hour, [-1, 10, 15, 18, 22, 24],
                         labels=["Morning", "Lunch", "Evening", "Dinner", "Late Night"])
print("Date range:", df.Order_Date.min().date(), "to", df.Order_Date.max().date())
df.to_csv(ROOT / "data" / "cleaned_data.csv", index=False)

# ---- 2. Objective 1: overall patterns ----
print("\nOrder_Value mean/median:", df.Order_Value.mean().round(2), df.Order_Value.median())
for col in ["Food_Category", "Restaurant_Name", "City", "Payment_Method", "Order_Status"]:
    print(f"\n{col} share %:\n", (df[col].value_counts(normalize=True) * 100).round(1).head(10))

# ---- 3. Objective 2: relationships ----
print("\nCorr:\n", df[["Order_Value", "Delivery_Time", "Rating", "Distance_km", "Discount", "Delivery_Fee"]].corr().round(3))
print("\nAvg value by city:\n", df.groupby("City").Order_Value.mean().round(1).sort_values(ascending=False))
print("\nRating by category:\n", df.groupby("Food_Category").Rating.mean().round(3).sort_values(ascending=False))
df["Delivery_Band"] = pd.cut(df.Delivery_Time, [0, 30, 45, 60, 100], labels=["<=30", "31-45", "46-60", "60+"])
print("\nRating by delivery band:\n", df.groupby("Delivery_Band", observed=True).Rating.agg(["mean", "count"]).round(3))

# ---- 4. Objective 3: group comparison ----
print("\nAvg delivery time by city:\n", df.groupby("City").Delivery_Time.mean().round(1).sort_values(ascending=False))
print("\nAvg rating by city:\n", df.groupby("City").Rating.mean().round(3).sort_values(ascending=False))
print("\nTop category per city:\n", df.groupby(["City", "Food_Category"]).size().groupby(level=0).idxmax())

# ---- 5. Objective 4: time trends ----
print("\nOrders by day:\n", df.Day.value_counts())
print("\nOrders by hour:\n", df.Hour.value_counts().sort_index())
print("\nOrders by month:\n", df.Month.value_counts().sort_index())
print("\nTop categories by slot:\n", df.groupby("Time_Slot", observed=True).Food_Category.agg(lambda s: s.value_counts().head(3).to_dict()))
print("\nStatus rate by city %:\n", (pd.crosstab(df.City, df.Order_Status, normalize="index") * 100).round(1))

# ---- Charts ----
def save(name): plt.tight_layout(); plt.savefig(ROOT / "charts" / name, dpi=130); plt.close()
sns.histplot(df.Order_Value, bins=40, kde=True); plt.title("Order Value Distribution (₹)"); save("01_order_value_distribution.png")
df.City.value_counts().plot.bar(color="#3b5bdb"); plt.title("Orders by City"); save("02_orders_by_city.png")
df.Food_Category.value_counts().sort_values().plot.barh(color="#7048e8"); plt.title("Orders by Food Category"); save("03_orders_by_category.png")
df.Restaurant_Name.value_counts().head(10).sort_values().plot.barh(color="#1c7ed6"); plt.title("Top 10 Restaurants by Orders"); save("04_top_restaurants.png")
df.Payment_Method.value_counts().plot.pie(autopct="%1.1f%%"); plt.ylabel(""); plt.title("Payment Methods"); save("05_payment_methods.png")
df.Order_Status.value_counts().plot.pie(autopct="%1.1f%%"); plt.ylabel(""); plt.title("Order Status"); save("06_order_status.png")
sns.scatterplot(data=df.sample(3000, random_state=1), x="Distance_km", y="Delivery_Time", alpha=.4); plt.title("Distance vs Delivery Time"); save("07_distance_vs_delivery.png")
sns.boxplot(data=df, x="Delivery_Band", y="Rating"); plt.title("Rating by Delivery Time Band (min)"); save("08_rating_by_delivery_band.png")
df.groupby("City").Order_Value.mean().sort_values().plot.barh(color="#2f9e44"); plt.title("Average Order Value by City (₹)"); save("09_aov_by_city.png")
df.Hour.value_counts().sort_index().plot.bar(color="#f08c00"); plt.title("Orders by Hour"); save("10_orders_by_hour.png")
df.Day.value_counts().reindex(["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]).plot.bar(color="#e8590c"); plt.title("Orders by Day of Week"); save("11_orders_by_day.png")
df.groupby("Month").size().plot(marker="o"); plt.xticks(rotation=45); plt.title("Monthly Orders"); save("12_monthly_orders.png")
sns.heatmap(df[["Order_Value","Delivery_Time","Rating","Distance_km","Discount","Delivery_Fee"]].corr(), annot=True, cmap="coolwarm", fmt=".2f"); plt.title("Correlation Matrix"); save("13_correlation.png")
