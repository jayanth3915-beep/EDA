# -*- coding: utf-8 -*-
"""
=============================================================================
 Exploratory Data Analysis (EDA) on Menu Nutrition Data
=============================================================================
 Dataset  : menu.csv
 Outputs  : Descriptive statistics report + publication-quality charts
=============================================================================
"""

import io
import os
import sys
import warnings

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns

warnings.filterwarnings("ignore")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATA_PATH = os.path.join(BASE_DIR, "data", "menu.csv")
DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DATA_PATH
DEFAULT_OUTPUT_ROOT = os.path.join(BASE_DIR, "output", "eda_charts")

if len(sys.argv) > 2:
    OUTPUT_DIR = sys.argv[2]
else:
    dataset_name = os.path.splitext(os.path.basename(DATA_PATH))[0]
    OUTPUT_DIR = os.path.join(DEFAULT_OUTPUT_ROOT, dataset_name)

os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook", font_scale=1.05)
PALETTE = ["#4361EE", "#F72585", "#7209B7", "#3A0CA3", "#4CC9F0", "#2A9D8F", "#E9C46A", "#E76F51"]
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
    "axes.titleweight": "bold",
    "axes.labelweight": "bold",
    "font.family": "sans-serif",
})


def save(fig, name):
    path = os.path.join(OUTPUT_DIR, f"{name}.png")
    fig.savefig(path)
    plt.close(fig)
    print(f"  [OK] Saved: {path}")


print("=" * 70)
print("  1. DATA LOADING")
print("=" * 70)
print(f"  Using data file: {DATA_PATH}")
print(f"  Output folder   : {OUTPUT_DIR}")

df = pd.read_csv(DATA_PATH)
print(f"\n  Loaded {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"  Columns: {df.columns.tolist()}")

# Clean column names for display and analysis friendliness.
df.columns = [col.strip() for col in df.columns]

numeric_cols = [
    "Calories",
    "Calories from Fat",
    "Total Fat",
    "Total Fat (% Daily Value)",
    "Saturated Fat",
    "Saturated Fat (% Daily Value)",
    "Trans Fat",
    "Cholesterol",
    "Cholesterol (% Daily Value)",
    "Sodium",
    "Sodium (% Daily Value)",
    "Carbohydrates",
    "Carbohydrates (% Daily Value)",
    "Dietary Fiber",
    "Dietary Fiber (% Daily Value)",
    "Sugars",
    "Protein",
    "Vitamin A (% Daily Value)",
    "Vitamin C (% Daily Value)",
    "Calcium (% Daily Value)",
    "Iron (% Daily Value)",
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print(f"\n  Missing values: {df.isnull().sum().sum()}")

print("\n" + "=" * 70)
print("  2. DESCRIPTIVE STATISTICS")
print("=" * 70)

summary_cols = ["Calories", "Total Fat", "Sodium", "Carbohydrates", "Protein", "Sugars"]
for col in summary_cols:
    series = df[col].dropna()
    print(f"\n  ── {col} ──")
    print(f"     Mean   : {series.mean():>10.2f}")
    print(f"     Median : {series.median():>10.2f}")
    print(f"     Min    : {series.min():>10.2f}")
    print(f"     Max    : {series.max():>10.2f}")
    print(f"     Std Dev: {series.std():>10.2f}")

print("\n" + "=" * 70)
print("  3. GENERATING VISUALIZATIONS")
print("=" * 70)

# Chart 1: Nutrition distributions
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Distribution of Key Nutrition Metrics", fontsize=16, y=1.02)
for ax, col, color in zip(axes.ravel(), ["Calories", "Total Fat", "Sodium", "Protein"], PALETTE[:4]):
    sns.histplot(df[col], kde=True, ax=ax, color=color, edgecolor="white", linewidth=0.5, alpha=0.75)
    ax.axvline(df[col].mean(), color="red", ls="--", lw=1.2, label=f"Mean = {df[col].mean():.1f}")
    ax.axvline(df[col].median(), color="green", ls=":", lw=1.2, label=f"Median = {df[col].median():.1f}")
    ax.set_title(col, fontsize=13)
    ax.legend(fontsize=8)
fig.tight_layout()
save(fig, "01_nutrition_distributions")

# Chart 2: Category counts and average calories
category_order = df["Category"].value_counts().index
category_stats = df.groupby("Category").agg(
    item_count=("Item", "count"),
    avg_calories=("Calories", "mean"),
    avg_fat=("Total Fat", "mean"),
).reindex(category_order)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Menu Category Analysis", fontsize=16, y=1.02)
sns.barplot(x=category_stats.index, y=category_stats["item_count"], ax=axes[0], palette="viridis", edgecolor="white")
axes[0].set_title("Number of Items by Category", fontsize=13)
axes[0].set_xlabel("Category")
axes[0].set_ylabel("Item Count")
axes[0].tick_params(axis="x", rotation=45)

sns.barplot(x=category_stats.index, y=category_stats["avg_calories"], ax=axes[1], palette="magma", edgecolor="white")
axes[1].set_title("Average Calories by Category", fontsize=13)
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Average Calories")
axes[1].tick_params(axis="x", rotation=45)
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}"))
fig.tight_layout()
save(fig, "02_category_analysis")

# Chart 3: Correlation heatmap
corr_cols = ["Calories", "Total Fat", "Sodium", "Carbohydrates", "Protein", "Sugars", "Dietary Fiber"]
fig, ax = plt.subplots(figsize=(9, 7))
corr = df[corr_cols].corr()
mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", center=0, mask=mask, square=True,
            linewidths=1, ax=ax, cbar_kws={"shrink": 0.8})
ax.set_title("Correlation Matrix - Core Nutrition Metrics", fontsize=14)
fig.tight_layout()
save(fig, "03_correlation_heatmap")

# Chart 4: Calories vs Total Fat by category
fig, ax = plt.subplots(figsize=(11, 7))
category_codes = df["Category"].astype("category").cat.codes
scatter = ax.scatter(df["Total Fat"], df["Calories"], c=category_codes, cmap="tab10", alpha=0.7,
                     s=45, edgecolors="white", linewidths=0.3)
ax.set_title("Calories vs. Total Fat", fontsize=15)
ax.set_xlabel("Total Fat")
ax.set_ylabel("Calories")
legend_categories = df["Category"].astype("category").cat.categories
handles = []
for idx, category in enumerate(legend_categories):
    handles.append(ax.scatter([], [], c=[plt.cm.tab10(idx % 10)], label=category, s=60))
ax.legend(handles=handles, title="Category", fontsize=9, loc="upper left", bbox_to_anchor=(1.02, 1))
fig.tight_layout()
save(fig, "04_calories_vs_fat_scatter")

# Chart 5: Top items by calories
highest_calories = df[["Item", "Calories"]].sort_values("Calories", ascending=False).head(10).sort_values("Calories")
fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(highest_calories["Item"], highest_calories["Calories"], color=sns.color_palette("rocket", 10), edgecolor="white")
ax.set_title("Top 10 Menu Items by Calories", fontsize=15)
ax.set_xlabel("Calories")
ax.set_ylabel("Item")
for bar, value in zip(bars, highest_calories["Calories"]):
    ax.text(value + 5, bar.get_y() + bar.get_height() / 2, f"{value:.0f}", va="center", fontsize=9)
fig.tight_layout()
save(fig, "05_top_calorie_items")

# Chart 6: Nutrient averages by category
avg_nutrients = df.groupby("Category")[["Calories", "Total Fat", "Sodium", "Carbohydrates", "Protein"]].mean().reindex(category_order)
fig, ax = plt.subplots(figsize=(14, 7))
avg_nutrients.plot(kind="bar", ax=ax, color=PALETTE[:5], edgecolor="white", width=0.8)
ax.set_title("Average Nutrients by Category", fontsize=15)
ax.set_xlabel("Category")
ax.set_ylabel("Average Value")
ax.tick_params(axis="x", rotation=45)
ax.legend(title="Metric", fontsize=9)
fig.tight_layout()
save(fig, "06_avg_nutrients_by_category")

print("\n" + "=" * 70)
print("  4. KEY TAKEAWAYS")
print("=" * 70)

most_caloric_item = df.loc[df["Calories"].idxmax(), "Item"]
most_caloric_value = df["Calories"].max()
highest_category = category_stats["avg_calories"].idxmax()
highest_category_value = category_stats["avg_calories"].max()

print(f"  Highest-calorie item   : {most_caloric_item} ({most_caloric_value:.0f} calories)")
print(f"  Highest-calorie group  : {highest_category} ({highest_category_value:.1f} avg calories)")
print(f"  Total menu items       : {df.shape[0]:,}")
print(f"  Unique categories      : {df['Category'].nunique():,}")

print("\n" + "=" * 70)
print(f"  ✅ EDA complete! 6 charts saved to: {OUTPUT_DIR}")
print("=" * 70)
