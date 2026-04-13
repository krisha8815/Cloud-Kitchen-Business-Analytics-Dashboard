import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_excel("kitchen_project.xlsx", sheet_name="Daily_Sales")
ingredients = pd.read_excel("kitchen_project.xlsx", sheet_name="Ingredient_Usage")

sales["Date"] = pd.to_datetime(sales["Date"])
ingredients["Date"] = pd.to_datetime(ingredients["Date"])
sales["Month"] = sales["Date"].dt.month_name()
ingredients["Month"] = ingredients["Date"].dt.month_name()

# --- Chart 1: Top 5 dishes by revenue ---
revenue_by_dish = sales.groupby("Dish Name")["Total Revenue (₹)"].sum()
revenue_by_dish = revenue_by_dish.sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 5))
plt.bar(revenue_by_dish.index, revenue_by_dish.values, color="green")
plt.title("Top 5 Dishes by Revenue")
plt.xlabel("Dish Name")
plt.ylabel("Total Revenue (₹)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("chart1_revenue.png")
plt.show()
print("Chart 1 saved!")

# --- Chart 2: Top 5 most wasted ingredients ---
waste_by_ingredient = ingredients.groupby("Ingredient")["Qty Wasted (kg)"].sum()
waste_by_ingredient = waste_by_ingredient.sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 5))
plt.bar(waste_by_ingredient.index, waste_by_ingredient.values, color="red")
plt.title("Top 5 Most Wasted Ingredients (kg)")
plt.xlabel("Ingredient")
plt.ylabel("Total Wasted (kg)")
plt.tight_layout()
plt.savefig("chart2_waste.png")
plt.show()
print("Chart 2 saved!")

# --- Chart 3: Monthly waste cost ---
month_order = ["January", "February", "March"]
waste_by_month = ingredients.groupby("Month")["Waste Cost (₹)"].sum()
waste_by_month = waste_by_month.reindex(month_order)

plt.figure(figsize=(8, 5))
plt.plot(waste_by_month.index, waste_by_month.values, marker="o", color="orange", linewidth=2)
plt.title("Monthly Waste Cost (₹)")
plt.xlabel("Month")
plt.ylabel("Waste Cost (₹)")
plt.tight_layout()
plt.savefig("chart3_monthly_waste.png")
plt.show()
print("Chart 3 saved!")