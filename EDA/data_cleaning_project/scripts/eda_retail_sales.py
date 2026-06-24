# -*- coding: utf-8 -*-
"""
=============================================================================
 Exploratory Data Analysis (EDA) on Retail Sales Data
=============================================================================
 Project  : OIBSIP – Retail Sales EDA
 Dataset  : retail_sales_dataset.csv  (1 000 transactions, 9 columns)
 Outputs  : Descriptive statistics report  +  12 publication-quality charts
=============================================================================
"""

import os
import warnings
import textwrap
import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats

warnings.filterwarnings("ignore")

# ── Paths ─────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DATA_PATH = os.path.join(BASE_DIR, "data", "retail_sales_dataset.csv")
DATA_PATH = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DATA_PATH
DEFAULT_OUTPUT_ROOT = os.path.join(BASE_DIR, "output", "eda_charts")

if len(sys.argv) > 2:
    OUTPUT_DIR = sys.argv[2]
else:
    dataset_name = os.path.splitext(os.path.basename(DATA_PATH))[0]
    OUTPUT_DIR = os.path.join(DEFAULT_OUTPUT_ROOT, dataset_name)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Style ─────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", context="notebook", font_scale=1.1)
PALETTE       = ["#4361EE", "#F72585", "#7209B7", "#3A0CA3", "#4CC9F0"]
PALETTE_PASTEL = ["#A8DADC", "#457B9D", "#1D3557", "#E63946", "#F1FAEE"]
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
    "axes.titleweight": "bold",
    "axes.labelweight": "bold",
    "font.family": "sans-serif",
})

def save(fig, name):
    """Save figure and close."""
    path = os.path.join(OUTPUT_DIR, f"{name}.png")
    fig.savefig(path)
    plt.close(fig)
    print(f"  [OK] Saved: {path}")

# ===========================================================================
#  1.  DATA LOADING & CLEANING
# ===========================================================================
print("=" * 70)
print("  1. DATA LOADING & CLEANING")
print("=" * 70)

print(f"  Using data file: {DATA_PATH}")
print(f"  Output folder   : {OUTPUT_DIR}")
df = pd.read_csv(DATA_PATH)
print(f"\n  Loaded {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"  Columns: {df.columns.tolist()}")

# Parse dates
df["Date"] = pd.to_datetime(df["Date"])

# Handle missing Gender values (2 nulls)
missing_gender = df["Gender"].isnull().sum()
print(f"\n  Missing values in 'Gender': {missing_gender}")
df["Gender"].fillna(df["Gender"].mode()[0], inplace=True)
print(f"  -> Filled with mode ('{df['Gender'].mode()[0]}')")

# Verify no remaining nulls
print(f"  Total remaining nulls: {df.isnull().sum().sum()}")

# Add derived columns for analysis
df["Month"]       = df["Date"].dt.to_period("M")
df["Month_dt"]    = df["Date"].dt.to_period("M").dt.to_timestamp()
df["Day_of_Week"] = df["Date"].dt.day_name()
df["Quarter"]     = df["Date"].dt.quarter
df["Age_Group"]   = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-64"],
)

print(f"\n  Derived columns added: Month, Day_of_Week, Quarter, Age_Group")
print(f"  Date range: {df['Date'].min().date()} -> {df['Date'].max().date()}")

# ===========================================================================
#  2.  DESCRIPTIVE STATISTICS
# ===========================================================================
print("\n" + "=" * 70)
print("  2. DESCRIPTIVE STATISTICS")
print("=" * 70)

numeric_cols = ["Age", "Quantity", "Price per Unit", "Total Amount"]

for col in numeric_cols:
    series = df[col]
    mode_val = series.mode().iloc[0]
    print(f"\n  ── {col} ──")
    print(f"     Mean   : {series.mean():>10.2f}")
    print(f"     Median : {series.median():>10.2f}")
    print(f"     Mode   : {mode_val:>10}")
    print(f"     Std Dev: {series.std():>10.2f}")
    print(f"     Min    : {series.min():>10}")
    print(f"     Max    : {series.max():>10}")
    print(f"     IQR    : {series.quantile(0.75) - series.quantile(0.25):>10.2f}")
    print(f"     Skew   : {series.skew():>10.3f}")

# ═══════════════════════════════════════════════════════════════════════════
#  3.  VISUALIZATIONS
# ═══════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("  3. GENERATING VISUALIZATIONS")
print("=" * 70)

# ── Chart 1: Distribution of Numeric Variables ───────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Distribution of Key Numeric Variables", fontsize=16, y=1.02)

for ax, col, color in zip(axes.ravel(), numeric_cols, PALETTE):
    sns.histplot(df[col], kde=True, ax=ax, color=color, edgecolor="white",
                 linewidth=0.5, alpha=0.7)
    ax.axvline(df[col].mean(), color="red", ls="--", lw=1.3, label=f"Mean = {df[col].mean():.1f}")
    ax.axvline(df[col].median(), color="green", ls=":", lw=1.3, label=f"Median = {df[col].median():.1f}")
    ax.set_title(col, fontsize=13)
    ax.legend(fontsize=8)

fig.tight_layout()
save(fig, "01_distributions")

# ── Chart 2: Monthly Sales Trend (Time Series) ──────────────────────────
monthly = df.groupby("Month_dt").agg(
    total_revenue=("Total Amount", "sum"),
    num_transactions=("Transaction ID", "count"),
    avg_order_value=("Total Amount", "mean"),
).reset_index()

fig, ax1 = plt.subplots(figsize=(14, 6))
color1, color2 = "#4361EE", "#F72585"

ax1.fill_between(monthly["Month_dt"], monthly["total_revenue"],
                 alpha=0.2, color=color1)
ax1.plot(monthly["Month_dt"], monthly["total_revenue"],
         marker="o", color=color1, lw=2.5, label="Total Revenue ($)")
ax1.set_xlabel("Month")
ax1.set_ylabel("Total Revenue ($)", color=color1, fontsize=12)
ax1.tick_params(axis="y", labelcolor=color1)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

ax2 = ax1.twinx()
ax2.plot(monthly["Month_dt"], monthly["num_transactions"],
         marker="s", color=color2, lw=2.5, ls="--", label="# Transactions")
ax2.set_ylabel("Number of Transactions", color=color2, fontsize=12)
ax2.tick_params(axis="y", labelcolor=color2)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=10)
ax1.set_title("Monthly Sales Revenue & Transaction Volume", fontsize=15)
fig.tight_layout()
save(fig, "02_monthly_sales_trend")

# ── Chart 3: Sales by Product Category ───────────────────────────────────
cat_sales = df.groupby("Product Category")["Total Amount"].agg(["sum", "mean", "count"]).reset_index()
cat_sales.columns = ["Category", "Total Revenue", "Avg Order Value", "Transactions"]
cat_sales = cat_sales.sort_values("Total Revenue", ascending=False)

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Product Category Analysis", fontsize=16, y=1.04)

colors = ["#4361EE", "#F72585", "#7209B7"]

# Total Revenue
bars = axes[0].barh(cat_sales["Category"], cat_sales["Total Revenue"], color=colors, edgecolor="white")
axes[0].set_title("Total Revenue", fontsize=13)
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
for bar, val in zip(bars, cat_sales["Total Revenue"]):
    axes[0].text(val - 500, bar.get_y() + bar.get_height() / 2,
                 f"${val:,.0f}", va="center", ha="right", fontweight="bold",
                 color="white", fontsize=10)

# Avg Order Value
axes[1].barh(cat_sales["Category"], cat_sales["Avg Order Value"], color=colors, edgecolor="white")
axes[1].set_title("Avg Order Value", fontsize=13)
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}"))

# Transaction Count
axes[2].barh(cat_sales["Category"], cat_sales["Transactions"], color=colors, edgecolor="white")
axes[2].set_title("Number of Transactions", fontsize=13)

fig.tight_layout()
save(fig, "03_product_category_analysis")

# ── Chart 4: Gender-based Analysis ───────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Customer Gender Analysis", fontsize=16, y=1.04)

gender_colors = {"Female": "#F72585", "Male": "#4361EE"}

# Pie chart
gender_counts = df["Gender"].value_counts()
axes[0].pie(gender_counts, labels=gender_counts.index, autopct="%1.1f%%",
            colors=[gender_colors[g] for g in gender_counts.index],
            startangle=90, explode=[0.03] * len(gender_counts),
            textprops={"fontsize": 12, "fontweight": "bold"})
axes[0].set_title("Customer Distribution", fontsize=13)

# Revenue by gender
gender_rev = df.groupby("Gender")["Total Amount"].sum()
axes[1].bar(gender_rev.index, gender_rev.values,
            color=[gender_colors[g] for g in gender_rev.index], edgecolor="white", width=0.5)
axes[1].set_title("Total Revenue by Gender", fontsize=13)
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Spending by category & gender
gender_cat = df.groupby(["Product Category", "Gender"])["Total Amount"].mean().unstack()
gender_cat.plot(kind="bar", ax=axes[2],
                color=[gender_colors[g] for g in gender_cat.columns],
                edgecolor="white", width=0.7)
axes[2].set_title("Avg Spend by Category & Gender", fontsize=13)
axes[2].set_xlabel("")
axes[2].tick_params(axis="x", rotation=0)
axes[2].legend(title="Gender", fontsize=9)

fig.tight_layout()
save(fig, "04_gender_analysis")

# ── Chart 5: Age Group Analysis ──────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Customer Age Group Analysis", fontsize=16, y=1.04)

age_order = ["18-25", "26-35", "36-45", "46-55", "56-64"]

# Count by age group
age_counts = df["Age_Group"].value_counts().reindex(age_order)
sns.barplot(x=age_counts.index, y=age_counts.values, palette="viridis", ax=axes[0], edgecolor="white")
axes[0].set_title("Customer Count by Age Group", fontsize=13)
axes[0].set_xlabel("Age Group")
axes[0].set_ylabel("Count")

# Revenue by age group
age_rev = df.groupby("Age_Group")["Total Amount"].sum().reindex(age_order)
sns.barplot(x=age_rev.index, y=age_rev.values, palette="magma", ax=axes[1], edgecolor="white")
axes[1].set_title("Total Revenue by Age Group", fontsize=13)
axes[1].set_xlabel("Age Group")
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Avg spending by age group
age_avg = df.groupby("Age_Group")["Total Amount"].mean().reindex(age_order)
sns.barplot(x=age_avg.index, y=age_avg.values, palette="coolwarm", ax=axes[2], edgecolor="white")
axes[2].set_title("Avg Spending by Age Group", fontsize=13)
axes[2].set_xlabel("Age Group")
axes[2].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}"))

fig.tight_layout()
save(fig, "05_age_group_analysis")

# ── Chart 6: Day-of-Week Patterns ────────────────────────────────────────
dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
dow_data = df.groupby("Day_of_Week").agg(
    transactions=("Transaction ID", "count"),
    revenue=("Total Amount", "sum"),
).reindex(dow_order)

fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(dow_order))
width = 0.35

bars1 = ax.bar(x - width / 2, dow_data["transactions"], width,
               label="Transactions", color="#4361EE", edgecolor="white")
ax2 = ax.twinx()
bars2 = ax2.bar(x + width / 2, dow_data["revenue"], width,
                label="Revenue ($)", color="#F72585", edgecolor="white", alpha=0.8)

ax.set_xticks(x)
ax.set_xticklabels(dow_order, rotation=45, ha="right")
ax.set_ylabel("Number of Transactions", color="#4361EE", fontsize=12)
ax2.set_ylabel("Revenue ($)", color="#F72585", fontsize=12)
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.set_title("Sales Activity by Day of Week", fontsize=15)

lines = [bars1, bars2]
labels = ["Transactions", "Revenue ($)"]
ax.legend(lines, labels, loc="upper right", fontsize=10)

fig.tight_layout()
save(fig, "06_day_of_week_patterns")

# ── Chart 7: Correlation Heatmap ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 6))
corr = df[numeric_cols].corr()
mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", center=0,
            mask=mask, square=True, linewidths=1, ax=ax,
            cbar_kws={"shrink": 0.8})
ax.set_title("Correlation Matrix – Numeric Variables", fontsize=14)
fig.tight_layout()
save(fig, "07_correlation_heatmap")

# ── Chart 8: Box Plots by Product Category ───────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Spending Distribution by Category", fontsize=16, y=1.02)

sns.boxplot(data=df, x="Product Category", y="Total Amount",
            palette=PALETTE[:3], ax=axes[0], linewidth=1.5)
axes[0].set_title("Total Amount per Transaction", fontsize=13)
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

sns.violinplot(data=df, x="Product Category", y="Total Amount",
               palette=PALETTE[:3], ax=axes[1], inner="box", linewidth=1.2)
axes[1].set_title("Distribution (Violin Plot)", fontsize=13)
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

fig.tight_layout()
save(fig, "08_category_boxplots")

# ── Chart 9: Quarterly Revenue by Category (Stacked) ────────────────────
quarterly_cat = df.groupby(["Quarter", "Product Category"])["Total Amount"].sum().unstack()

fig, ax = plt.subplots(figsize=(10, 6))
quarterly_cat.plot(kind="bar", stacked=True, ax=ax,
                   color=PALETTE[:3], edgecolor="white", width=0.6)
ax.set_title("Quarterly Revenue by Product Category", fontsize=15)
ax.set_xlabel("Quarter", fontsize=12)
ax.set_ylabel("Revenue ($)", fontsize=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend(title="Category", fontsize=10, bbox_to_anchor=(1.02, 1))
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
save(fig, "09_quarterly_revenue_stacked")

# ── Chart 10: Age vs Total Amount Scatter ────────────────────────────────
fig, ax = plt.subplots(figsize=(12, 6))
scatter = ax.scatter(
    df["Age"], df["Total Amount"],
    c=df["Product Category"].astype("category").cat.codes,
    cmap="viridis", alpha=0.5, s=40, edgecolors="white", linewidths=0.3,
)
# Add trend line
z = np.polyfit(df["Age"], df["Total Amount"], 1)
p = np.poly1d(z)
ax.plot(sorted(df["Age"].unique()), p(sorted(df["Age"].unique())),
        color="#F72585", lw=2.5, ls="--", label=f"Trend (slope={z[0]:.2f})")

ax.set_title("Age vs. Total Spending per Transaction", fontsize=15)
ax.set_xlabel("Age", fontsize=12)
ax.set_ylabel("Total Amount ($)", fontsize=12)
ax.legend(fontsize=10)

# Custom legend for categories
categories = df["Product Category"].unique()
for i, cat in enumerate(categories):
    ax.scatter([], [], c=[plt.cm.viridis(i / (len(categories) - 1))],
               label=cat, s=60)
ax.legend(fontsize=9, loc="upper right")
fig.tight_layout()
save(fig, "10_age_vs_spending_scatter")

# ── Chart 11: Top 10 Customers by Revenue ────────────────────────────────
top_customers = (df.groupby("Customer ID")["Total Amount"]
                 .sum()
                 .nlargest(10)
                 .sort_values(ascending=True))

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top_customers.index, top_customers.values,
               color=sns.color_palette("viridis", 10), edgecolor="white")
ax.set_title("Top 10 Customers by Total Revenue", fontsize=15)
ax.set_xlabel("Total Revenue ($)", fontsize=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))

for bar, val in zip(bars, top_customers.values):
    ax.text(val + 20, bar.get_y() + bar.get_height() / 2,
            f"${val:,.0f}", va="center", fontsize=9)

fig.tight_layout()
save(fig, "11_top_customers")

# ── Chart 12: Heatmap – Avg Spending by Age Group × Category ─────────────
pivot = df.pivot_table(values="Total Amount", index="Age_Group",
                       columns="Product Category", aggfunc="mean")
pivot = pivot.reindex(age_order)

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd",
            linewidths=1, ax=ax, cbar_kws={"label": "Avg Spend ($)"})
ax.set_title("Avg Spending: Age Group × Product Category", fontsize=14)
ax.set_ylabel("Age Group")
ax.set_xlabel("Product Category")
fig.tight_layout()
save(fig, "12_age_category_heatmap")

# ═══════════════════════════════════════════════════════════════════════════
#  4.  KEY INSIGHTS & RECOMMENDATIONS
# ═══════════════════════════════════════════════════════════════════════════
print("\n" + "=" * 70)
print("  4. KEY INSIGHTS & RECOMMENDATIONS")
print("=" * 70)

# Compute insights
total_revenue = df["Total Amount"].sum()
best_month = monthly.loc[monthly["total_revenue"].idxmax()]
worst_month = monthly.loc[monthly["total_revenue"].idxmin()]
best_category = cat_sales.iloc[0]
best_age_group = df.groupby("Age_Group")["Total Amount"].sum().idxmax()
best_age_revenue = df.groupby("Age_Group")["Total Amount"].sum().max()
gender_higher = df.groupby("Gender")["Total Amount"].sum().idxmax()
avg_basket = df["Total Amount"].mean()
best_dow = dow_data["revenue"].idxmax()

insights = f"""
  +--------------------------------------------------------------------+
  |                     KEY FINDINGS                                   |
  +--------------------------------------------------------------------+
  |                                                                    |
  |  Total Revenue           : ${total_revenue:>12,.0f}                       |
  |  Average Basket Size     : ${avg_basket:>12,.2f}                       |
  |  Total Transactions      : {df.shape[0]:>12,}                       |
  |  Unique Customers        : {df['Customer ID'].nunique():>12,}                       |
  |                                                                    |
  |  Best Month (Revenue)    : {best_month['Month_dt'].strftime('%b %Y'):>12}  (${best_month['total_revenue']:>10,.0f})  |
  |  Worst Month (Revenue)   : {worst_month['Month_dt'].strftime('%b %Y'):>12}  (${worst_month['total_revenue']:>10,.0f})  |
  |  Best Product Category   : {best_category['Category']:>12}  (${best_category['Total Revenue']:>10,.0f})  |
  |  Highest-Spending Age Grp: {best_age_group:>12}  (${best_age_revenue:>10,.0f})  |
  |  Higher-Spending Gender  : {gender_higher:>12}                       |
  |  Best Day of Week        : {best_dow:>12}                       |
  |                                                                    |
  +--------------------------------------------------------------------+
"""
print(insights)

recommendations = """
  +--------------------------------------------------------------------+
  |                  ACTIONABLE RECOMMENDATIONS                        |
  +--------------------------------------------------------------------+
  |                                                                    |
  |  1. PRODUCT STRATEGY                                               |
  |     - Clothing leads in revenue -- expand inventory & seasonal     |
  |       collections to capitalize on strong demand.                  |
  |     - Electronics has high avg order value -- consider upselling   |
  |       accessories and extended warranties.                         |
  |     - Beauty has fewer transactions -- run promotional campaigns   |
  |       (bundling, loyalty rewards) to boost volume.                 |
  |                                                                    |
  |  2. CUSTOMER TARGETING                                             |
  |     - Focus marketing on the top-spending age group with           |
  |       personalized offers and loyalty programs.                    |
  |     - Gender split is balanced -- maintain gender-neutral          |
  |       marketing while testing targeted campaigns.                  |
  |                                                                    |
  |  3. TIME-BASED STRATEGIES                                          |
  |     - Identify and capitalize on peak months with flash sales      |
  |       and exclusive product launches.                              |
  |     - Address low-performing months with clearance events and      |
  |       aggressive digital marketing.                                |
  |     - Optimize staffing and inventory for best-performing days.    |
  |                                                                    |
  |  4. REVENUE OPTIMIZATION                                           |
  |     - Top 10 customers drive significant revenue -- create a VIP  |
  |       program with exclusive perks and early access.               |
  |     - Increase average basket size through cross-selling and       |
  |       quantity-based discounts.                                    |
  |                                                                    |
  +--------------------------------------------------------------------+
"""
print(recommendations)

print("=" * 70)
print(f"  ✅ EDA complete! {12} charts saved to: {OUTPUT_DIR}")
print("=" * 70)
