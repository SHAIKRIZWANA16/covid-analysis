# covid_analysis.py
"""
COVID-19 global dataset analysis using owid_covid_data.csv.
Run: python3 covid_analysis.py
Outputs:
 - outputs/figures/*.png
 - outputs/processed_covid.csv
"""

import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt


# ------------ Setup Output Folders ------------
OUT_DIR = "outputs"
FIG_DIR = os.path.join(OUT_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ------------ Load COVID Dataset ------------
df = pd.read_csv("/Users/rizwanashaik/Desktop/covid-analysis/owid-covid-data.csv")

print("Dataset shape:", df.shape)
print(df.head().to_string(index=False))

# Convert date string to datetime
df['date'] = pd.to_datetime(df['date'])

# Filter: remove rows without location
df = df.dropna(subset=['location'])

# ------------ Basic Summary ------------
print("\nMissing values:")
print(df.isnull().sum())

print("\nAvailable countries:", len(df['location'].unique()))

# ------------ Global Trend (Daily Cases) ------------
global_daily = df.groupby('date')['new_cases'].sum().reset_index()

plt.figure(figsize=(10,5))
sns.lineplot(data=global_daily, x='date', y='new_cases')
plt.title("Global Daily New COVID Cases")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.savefig(os.path.join(FIG_DIR, "global_daily_cases.png"))
plt.close()

# ------------ Country-Wise Trend (Example: India) ------------
country = "India"
df_india = df[df['location'] == country]

plt.figure(figsize=(10,5))
sns.lineplot(data=df_india, x='date', y='new_cases')
plt.title(f"Daily New COVID Cases – {country}")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.savefig(os.path.join(FIG_DIR, f"{country.lower()}_daily_cases.png"))
plt.close()

# ------------ Monthly Summary ------------
df['month'] = df['date'].dt.to_period('M')

monthly = df.groupby(['location', 'month'])[['new_cases', 'new_deaths']].sum().reset_index()

print("\nMonthly summary sample:")
print(monthly.head().to_string(index=False))

# Save processed COVID data
monthly.to_csv(os.path.join(OUT_DIR, "processed_covid.csv"), index=False)
print(f"\nSaved processed data: {os.path.join(OUT_DIR, 'processed_covid.csv')}")

# ------------ Top Countries by Total Cases ------------
total_cases = df.groupby("location")["total_cases"].max().reset_index()
top10 = total_cases.sort_values("total_cases", ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(data=top10, x="location", y="total_cases")
plt.xticks(rotation=45)
plt.title("Top 10 Countries by Total COVID Cases")
plt.savefig(os.path.join(FIG_DIR, "top10_total_cases.png"))
plt.close()

print("\nTop 10 countries with highest total cases:")
print(top10)

print("\nAnalysis complete. Check outputs/ folder.")
