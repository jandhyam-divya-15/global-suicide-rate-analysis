import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("master.csv")

print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)

# ---------------------------
# 1. Suicide Trend by Year
# ---------------------------
yearly = df.groupby("year")["suicides_no"].sum()

plt.figure(figsize=(10,5))
plt.plot(yearly.index, yearly.values)
plt.title("Global Suicides Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Suicides")
plt.grid(True)
plt.savefig("yearly_trend.png")
plt.close()

# ---------------------------
# 2. Male vs Female Analysis
# ---------------------------
gender = df.groupby("sex")["suicides_no"].sum()

plt.figure(figsize=(6,5))
gender.plot(kind="bar")
plt.title("Male vs Female Suicides")
plt.ylabel("Number of Suicides")
plt.savefig("gender_analysis.png")
plt.close()

# ---------------------------
# 3. Age Group Analysis
# ---------------------------
age = df.groupby("age")["suicides_no"].sum()

plt.figure(figsize=(10,5))
age.plot(kind="bar")
plt.title("Suicides by Age Group")
plt.ylabel("Number of Suicides")
plt.savefig("age_group_analysis.png")
plt.close()

# ---------------------------
# 4. Top 10 Countries
# ---------------------------
country = (
    df.groupby("country")["suicides_no"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))
country.plot(kind="bar")
plt.title("Top 10 Countries by Suicide Count")
plt.ylabel("Number of Suicides")
plt.savefig("top_countries.png")
plt.close()

print("\nCharts Generated Successfully!")