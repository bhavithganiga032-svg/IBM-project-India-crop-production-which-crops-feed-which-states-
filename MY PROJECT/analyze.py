"""
Crop Production Data Analysis
Reads, cleans, computes statistics, and generates charts.
All outputs go to the 'output/' folder.
"""

import os
import json
import warnings
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # non-interactive backend – no GUI window needed
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

warnings.filterwarnings("ignore")

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
DATA_FILE  = os.path.join(BASE_DIR, "data_crop_production.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

CHART_DIR  = os.path.join(OUTPUT_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# ── Colour palette ─────────────────────────────────────────────────────────────
COLORS = ["#3b82d4", "#7c5cd8", "#22c55e", "#f59e0b", "#ef4444",
          "#06b6d4", "#ec4899", "#84cc16", "#f97316", "#6366f1"]

# ══════════════════════════════════════════════════════════════════════════════
# 1. LOAD & CLEAN
# ══════════════════════════════════════════════════════════════════════════════
print("Loading data …")
df = pd.read_csv(DATA_FILE)

total_rows_raw     = len(df)
missing_before     = df.isnull().sum().to_dict()

# ── Cleaning Step 1 : Strip leading/trailing whitespace from all string cols ──
# Season has 11 trailing spaces in every row (246,091 affected cells).
# State_Name has trailing spaces in 'Telangana ' (5,649) and
# 'Jammu and Kashmir ' (1,634) = 7,283 cells.
# Crop 'Coconut ' has a trailing space in 1,985 cells.
ws_before = {
    "Season"      : int((df["Season"].str.startswith(" ") | df["Season"].str.endswith(" ")).sum()),
    "State_Name"  : int((df["State_Name"].str.startswith(" ") | df["State_Name"].str.endswith(" ")).sum()),
    "Crop"        : int((df["Crop"].str.startswith(" ") | df["Crop"].str.endswith(" ")).sum()),
}
for col in ["State_Name", "District_Name", "Season", "Crop"]:
    df[col] = df[col].str.strip()
ws_after = {col: int((df[col].str.startswith(" ") | df[col].str.endswith(" ")).sum())
            for col in ws_before}

# ── Cleaning Step 2 : Fix internal double-spaces in Crop names ───────────────
# 'Peas  (vegetable)'  → 'Peas (vegetable)'   (11 rows)
# 'Other  Rabi pulses' → 'Other Rabi pulses'   (3,180 rows)
double_space_before = {
    "Peas  (vegetable)" : int((df["Crop"] == "Peas  (vegetable)").sum()),
    "Other  Rabi pulses": int((df["Crop"] == "Other  Rabi pulses").sum()),
}
df["Crop"] = df["Crop"].str.replace(r"  +", " ", regex=True)
double_space_after = {
    "Peas (vegetable)" : int((df["Crop"] == "Peas (vegetable)").sum()),
    "Other Rabi pulses": int((df["Crop"] == "Other Rabi pulses").sum()),
}

# ── Cleaning Step 3 : Coerce numeric columns ─────────────────────────────────
df["Area"]       = pd.to_numeric(df["Area"],       errors="coerce")
df["Production"] = pd.to_numeric(df["Production"], errors="coerce")

# ── Cleaning Step 4 : Drop rows where BOTH Area AND Production are missing ────
rows_before_drop = len(df)
df.dropna(subset=["Area", "Production"], how="all", inplace=True)
rows_dropped = rows_before_drop - len(df)

# ── Cleaning Step 5 : Impute remaining NaNs with column median ────────────────
prod_null_before = int(df["Production"].isna().sum())
area_null_before = int(df["Area"].isna().sum())
df["Area"].fillna(df["Area"].median(),             inplace=True)
df["Production"].fillna(df["Production"].median(), inplace=True)

# ── Derived column ────────────────────────────────────────────────────────────
df["Yield"] = df["Production"] / df["Area"].replace(0, np.nan)

total_rows_clean = len(df)
print(f"  Raw rows  : {total_rows_raw:,}")
print(f"  Clean rows: {total_rows_clean:,}")
print(f"  Rows dropped : {rows_dropped}")
print(f"  Prod NaNs imputed: {prod_null_before}")
print(f"  Whitespace fixed – Season: {ws_before['Season']}, "
      f"State: {ws_before['State_Name']}, Crop: {ws_before['Crop']}")
print(f"  Double-space crop names fixed: "
      f"Peas={double_space_before['Peas  (vegetable)']}, "
      f"Rabi pulses={double_space_before['Other  Rabi pulses']}")

# ══════════════════════════════════════════════════════════════════════════════
# 2. SUMMARY STATISTICS
# ══════════════════════════════════════════════════════════════════════════════
print("Computing statistics …")

stats = {
    "total_records"      : int(total_rows_clean),
    "total_states"       : int(df["State_Name"].nunique()),
    "total_districts"    : int(df["District_Name"].nunique()),
    "total_crops"        : int(df["Crop"].nunique()),
    "year_range"         : f"{int(df['Crop_Year'].min())} – {int(df['Crop_Year'].max())}",
    "total_area_mha"     : round(float(df["Area"].sum() / 1e6), 2),
    "total_production_mt": round(float(df["Production"].sum() / 1e6), 2),
    "missing_before"     : {k: int(v) for k, v in missing_before.items()},
    "rows_dropped"       : rows_dropped,
    "cleaning": {
        "ws_before"            : ws_before,
        "ws_after"             : ws_after,
        "double_space_before"  : double_space_before,
        "double_space_after"   : double_space_after,
        "prod_null_before"     : prod_null_before,
        "area_null_before"     : area_null_before,
        "prod_null_after"      : int(df["Production"].isna().sum()),
        "area_null_after"      : int(df["Area"].isna().sum()),
    },
}

# Top 10 crops by total production
top_crops = (
    df.groupby("Crop")["Production"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Top 10 states by total production
top_states = (
    df.groupby("State_Name")["Production"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Production by year
yearly = (
    df.groupby("Crop_Year")[["Area", "Production"]]
    .sum()
    .reset_index()
    .sort_values("Crop_Year")
)

# Production by season
season_prod = (
    df.groupby("Season")["Production"]
    .sum()
    .sort_values(ascending=False)
)

# Top 10 crops by average yield
top_yield = (
    df.groupby("Crop")["Yield"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .dropna()
)

# ══════════════════════════════════════════════════════════════════════════════
# 3. CHARTS  (saved as PNG)
# ══════════════════════════════════════════════════════════════════════════════
print("Generating charts …")

def savefig(name):
    path = os.path.join(CHART_DIR, name)
    plt.tight_layout()
    plt.savefig(path, dpi=130, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {name}")
    return f"charts/{name}"

chart_paths = {}

# --- Chart 1: Top 10 Crops by Production (Horizontal Bar) -------------------
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(top_crops.index[::-1], top_crops.values[::-1] / 1e6,
               color=COLORS[:len(top_crops)])
ax.set_xlabel("Total Production (Million Tonnes)")
ax.set_title("Top 10 Crops by Total Production", fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}M"))
for bar, val in zip(bars, top_crops.values[::-1]):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
            f"{val/1e6:.1f}M", va="center", fontsize=8)
chart_paths["top_crops"] = savefig("top_crops.png")

# --- Chart 2: Top 10 States by Production (Bar) ------------------------------
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(top_states.index, top_states.values / 1e6, color=COLORS[:len(top_states)])
ax.set_ylabel("Total Production (Million Tonnes)")
ax.set_title("Top 10 States by Total Production", fontweight="bold")
ax.set_xticklabels(top_states.index, rotation=30, ha="right", fontsize=8)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}M"))
chart_paths["top_states"] = savefig("top_states.png")

# --- Chart 3: Yearly Production Trend (Line) ---------------------------------
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(yearly["Crop_Year"], yearly["Production"] / 1e6,
        color=COLORS[0], linewidth=2, marker="o", markersize=4, label="Production")
ax2 = ax.twinx()
ax2.plot(yearly["Crop_Year"], yearly["Area"] / 1e6,
         color=COLORS[1], linewidth=2, linestyle="--", marker="s",
         markersize=4, label="Area")
ax.set_xlabel("Year")
ax.set_ylabel("Production (Million Tonnes)", color=COLORS[0])
ax2.set_ylabel("Area (Million Ha)", color=COLORS[1])
ax.set_title("Year-wise Production & Area Trend", fontweight="bold")
lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
chart_paths["yearly_trend"] = savefig("yearly_trend.png")

# --- Chart 4: Production by Season (Pie) ------------------------------------
fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    season_prod.values,
    labels=season_prod.index,
    autopct="%1.1f%%",
    colors=COLORS[:len(season_prod)],
    startangle=140,
    pctdistance=0.82,
)
for t in autotexts:
    t.set_fontsize(9)
ax.set_title("Production Share by Season", fontweight="bold")
chart_paths["season_pie"] = savefig("season_pie.png")

# --- Chart 5: Top 10 Crops by Average Yield ----------------------------------
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(top_yield.index[::-1], top_yield.values[::-1],
               color=COLORS[:len(top_yield)])
ax.set_xlabel("Average Yield (Tonnes / Ha)")
ax.set_title("Top 10 Crops by Average Yield", fontweight="bold")
for bar, val in zip(bars, top_yield.values[::-1]):
    ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height() / 2,
            f"{val:,.0f}", va="center", fontsize=8)
chart_paths["top_yield"] = savefig("top_yield.png")

# --- Chart 6: Area vs Production Scatter (top 500 rows, log scale) -----------
sample = df[df["Area"] > 0].dropna(subset=["Production"]).sample(
    min(500, len(df)), random_state=42)
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(sample["Area"], sample["Production"],
           alpha=0.45, s=18, color=COLORS[0], edgecolors="none")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Area (Ha) — log scale")
ax.set_ylabel("Production (Tonnes) — log scale")
ax.set_title("Area vs Production (sample of 500 records)", fontweight="bold")
chart_paths["scatter"] = savefig("scatter.png")

# ══════════════════════════════════════════════════════════════════════════════
# 4. EXPORT JSON  (picked up by the HTML page)
# ══════════════════════════════════════════════════════════════════════════════
print("Writing JSON …")

payload = {
    "stats"      : stats,
    "chart_paths": chart_paths,
    "top_crops"  : {k: float(v) for k, v in top_crops.items()},
    "top_states" : {k: float(v) for k, v in top_states.items()},
    "yearly"     : yearly.to_dict(orient="list"),
    "season_prod": {k: float(v) for k, v in season_prod.items()},
    "top_yield"  : {k: float(v) for k, v in top_yield.items()},
}

json_path = os.path.join(OUTPUT_DIR, "results.json")
with open(json_path, "w") as f:
    json.dump(payload, f, indent=2)

print(f"\nDONE  Analysis complete.  All outputs are in:  {OUTPUT_DIR}")
print("   Open  output/report.html  in your browser to see the full report.")
