"""Public Transportation Analysis.

Expected CSV fields: trip_date, route_name, passengers, revenue,
vehicle_id, payment_type. Adjust column names if your CSV differs.

Run: python public_transport_analysis.py
"""
import pandas as pd
import matplotlib.pyplot as plt

FILE_PATH = "public_transport.csv"  # Change this to your CSV filename/path.

# 1. Load and explore data
df = pd.read_csv(FILE_PATH)
print("Preview:\n", df.head())
print("\nInfo:")
df.info()
print("\nSummary:\n", df.describe(include="all"))

# Parse date/time values; invalid entries become NaT
df["trip_date"] = pd.to_datetime(df["trip_date"], errors="coerce")

# 2. KPI summary
total_revenue = df["revenue"].sum()
total_passengers = df["passengers"].sum()
total_trips = len(df)
print(f"\nTotal revenue: {total_revenue:,.2f}")
print(f"Total passengers: {total_passengers:,.0f}")
print(f"Total trips: {total_trips:,}")

# 3. Revenue by route (top 10)
revenue_by_route = (
    df.groupby("route_name", dropna=False)["revenue"]
    .sum().sort_values(ascending=False)
)
print("\nRevenue by route:\n", revenue_by_route)
revenue_by_route.head(10).sort_values().plot(kind="barh", figsize=(9, 5))
plt.title("Top 10 Routes by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Route")
plt.tight_layout()
plt.show()

# 4. Passengers by vehicle
passengers_by_vehicle = (
    df.groupby("vehicle_id", dropna=False)["passengers"]
    .sum().sort_values(ascending=False)
)
print("\nPassengers by vehicle:\n", passengers_by_vehicle)
passengers_by_vehicle.plot(kind="bar", figsize=(9, 5))
plt.title("Passengers by Vehicle")
plt.xlabel("Vehicle ID")
plt.ylabel("Total Passengers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. Trips by payment type
trips_by_payment = df["payment_type"].value_counts(dropna=False)
print("\nTrips by payment type:\n", trips_by_payment)
trips_by_payment.plot(kind="pie", autopct="%1.1f%%", figsize=(7, 7))
plt.title("Trips by Payment Type")
plt.ylabel("")
plt.tight_layout()
plt.show()

# 6. Passenger totals by payment type
passengers_by_payment = (
    df.groupby("payment_type", dropna=False)["passengers"]
    .sum().sort_values(ascending=False)
)
print("\nPassengers by payment type:\n", passengers_by_payment)

# 7. Trips by hour and time period (requires trip_date to include time)
valid_times = df.dropna(subset=["trip_date"]).copy()
valid_times["trip_hour"] = valid_times["trip_date"].dt.hour
trips_by_hour = valid_times.groupby("trip_hour").size().sort_index()
print("\nTrips by hour:\n", trips_by_hour)
trips_by_hour.plot(kind="line", marker="o", figsize=(9, 5))
plt.title("Trips by Hour")
plt.xlabel("Hour of Day (0-23)")
plt.ylabel("Number of Trips")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()
plt.show()

# 8. Categorize trip times
# If trip_date contains date only (00:00 for every record), this analysis
# won't be meaningful; use a separate time column if available.
def classify_hour(hour):
    if 6 <= hour <= 11:
        return "Morning"
    if 12 <= hour <= 17:
        return "Afternoon"
    if 18 <= hour <= 21:
        return "Evening"
    return "Night"

valid_times["time_period"] = valid_times["trip_hour"].apply(classify_hour)
trips_by_period = valid_times.groupby("time_period").size().sort_values(ascending=False)
print("\nTrips by time period:\n", trips_by_period)

# 9. Monthly revenue trend (groups by year and month)
valid_dates = df.dropna(subset=["trip_date"]).copy()
valid_dates["month"] = valid_dates["trip_date"].dt.to_period("M")
monthly_revenue = valid_dates.groupby("month")["revenue"].sum().sort_index()
print("\nMonthly revenue:\n", monthly_revenue)
if not monthly_revenue.empty:
    monthly_revenue.index = monthly_revenue.index.astype(str)
    monthly_revenue.plot(kind="line", marker="o", figsize=(9, 5))
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# 10. Trips with more than 100 passengers
trips_over_100 = df.loc[df["passengers"] > 100]
print("\nTrips with more than 100 passengers:\n", trips_over_100)

# 11. Export summary tables to CSV for reuse
revenue_by_route.rename("total_revenue").to_csv("revenue_by_route.csv")
passengers_by_vehicle.rename("total_passengers").to_csv("passengers_by_vehicle.csv")
trips_by_payment.rename("total_trips").to_csv("trips_by_payment_type.csv")
print("\nAnalysis completed. Summary CSV files exported.")
