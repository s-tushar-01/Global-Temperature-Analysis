from src.preprocess import preprocess_data
from src.database import store_to_db
from src.analysis import monthly_average
from src.visualize import plot_trend
import os

# =========================
# CONFIG
# =========================

file_path = "data/GlobalLandTemperaturesByCity.csv"
START_DATE = "2012-11-01"
END_DATE = "2013-01-31"

# =========================
# RUN PIPELINE
# =========================

if not os.path.exists(file_path):
    print("❌ File not found. Check file name inside data folder.")
    exit()

print("📂 Loading and preprocessing data...")
df = preprocess_data(file_path, START_DATE, END_DATE)

if df.empty:
    print("⚠️ No data found in selected date range.")
    exit()

print("💾 Storing data into database...")
store_to_db(df)

print("📊 Running SQL analysis...")
result = monthly_average()
print("\nMonthly Average Temperature:")
print(result)

print("📈 Generating plot...")
plot_trend(result)

print("\n✅ Project executed successfully!")