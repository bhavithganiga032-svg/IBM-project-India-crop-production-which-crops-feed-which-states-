# 🌾 India Crop Production — Which Crops Feed Which States?

> An end-to-end Exploratory Data Analysis of agricultural crop production across India  
> spanning **19 years (1997–2015)**, built with Python and delivered as a fully self-contained HTML report.

---

## 📋 Project Info

| Field | Details |
|---|---|
| **Student** | Bhavith |
| **Roll No** | 26250125 |
| **Branch** | MCA |
| **Year** | 1st Year |
| **College** | St. Aloysius |
| **Date** | 19 / 12 / 2026 |

---

## 📌 Overview

This project analyses India's crop production dataset from Kaggle to answer the central question:

> **Which crops dominate production in which states, and why?**

The analysis covers data loading, cleaning, statistical exploration, correlation analysis, visualisation, and a rich HTML report — complete with an **AI Assist** feature powered by Groq's Llama 3.3-70b model that lets readers ask questions directly about the data.

---

## 📂 Project Structure

```
MY PROJECT/
│
├── analyze.py                  # Main Python analysis script
├── data_crop_production.csv    # Raw dataset (from Kaggle)
├── README.md                   # This file
│
└── output/
    ├── report.html             # Full interactive HTML report
    ├── results.json            # Computed stats & chart data (auto-generated)
    └── charts/
        ├── yearly_trend.png    # Year-wise production & area trend
        ├── top_crops.png       # Top 10 crops by total production
        ├── top_states.png      # Top 10 states by total production
        ├── season_pie.png      # Production share by season
        ├── top_yield.png       # Top 10 crops by average yield
        └── scatter.png         # Area vs Production scatter plot
```

---

## 📊 Dataset

| Property | Value |
|---|---|
| **Source** | [Kaggle — abhinand05/crop-production-in-india](https://www.kaggle.com/datasets/abhinand05/crop-production-in-india) |
| **Records** | 246,091 rows |
| **States / UTs** | 33 |
| **Districts** | 646 |
| **Unique Crops** | 124 |
| **Year Range** | 1997 – 2015 |
| **Columns** | `State_Name`, `District_Name`, `Crop_Year`, `Season`, `Crop`, `Area` (Ha), `Production` (T) |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3** | Core analysis |
| **pandas** | Data loading, cleaning, aggregation |
| **NumPy** | Numerical operations, yield computation |
| **Matplotlib** | Chart generation (6 PNG charts) |
| **HTML / CSS / JS** | Self-contained interactive report |
| **Groq API** | AI Assist chat (Llama 3.3-70b-versatile) |

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Install dependencies
```bash
pip install pandas numpy matplotlib
```

### 3. Run the analysis
```bash
python analyze.py
```

This will:
- Load and clean `data_crop_production.csv`
- Compute all statistics
- Generate 6 charts into `output/charts/`
- Write `output/results.json`

### 4. Open the report
```
output/report.html
```
Open this file in any modern browser — no server required.

---

## 🧹 Data Cleaning Pipeline

| Step | Issue | Fix |
|---|---|---|
| Whitespace stripping | 255,369 cells with leading/trailing spaces across `Season`, `State_Name`, `Crop` | `str.strip()` on all string columns |
| Double internal spaces | `"Other  Rabi pulses"` (3,180), `"Peas  (vegetable)"` (11) | `str.replace(r"  +", " ", regex=True)` |
| Numeric coercion | Non-numeric characters in `Area` / `Production` | `pd.to_numeric(..., errors='coerce')` |
| Missing Production | 3,730 NaN values (1.52% of rows) | Filled with column **median** |
| Zero-production rows | 3,523 rows with Production = 0 and Area > 0 | **Kept** — represent genuine crop failures |
| Rows dropped | 0 | No rows were removed |

---

## 📈 Key Findings

- **Coconut dominates** India's output — accounting for **92%** of all recorded production tonnes, driven by Kerala, Tamil Nadu, and Andhra Pradesh.
- **Kerala leads all states** with 97,880 million tonnes — nearly **5× more** than second-placed Andhra Pradesh (17,324 M T). This gap is almost entirely explained by Coconut production.
- **Whole Year crops contribute 95.2%** of total production. Kharif crops follow at 2.9%.
- **Area ↔ Production** has the strongest correlation — Spearman r = **0.877**, R² = 0.758 (log-space).
- **No meaningful time trend** in production — Spearman r = −0.017 year-over-year.
- **Peak year: 2011** — 14.3 billion tonnes, driven by a Kerala Coconut bumper harvest.
- **Coconut yield of 4,040 T/Ha** is an outlier — it is counted in nuts (units), not weight.

---

## 🗂️ Report Sections

The HTML report (`output/report.html`) is organised into 11 sections navigable via the left sidebar:

| # | Section | Contents |
|---|---|---|
| 1 | About the Dataset | Overview, metadata, dataset description |
| 2 | Data Preview | First 7 rows of the raw CSV |
| 3 | Data Cleaning | Step-by-step cleaning log with before/after counts |
| 4 | Key Performance Indicators | 25+ KPI cards across 5 category groups |
| 5 | Data Quality Summary | Missing values, duplicates, imputation summary |
| 6 | Data Distribution | Histograms, box plots, top-N frequency charts |
| 7 | Data Correlation | Spearman heatmap, Area↔Production, Season/State effects |
| 8 | Visual Analysis | 6 matplotlib charts embedded as images |
| 9 | Ranked Tables | Top 10 crops, states, seasons by production & yield |
| 10 | Key Findings | 6 insight cards summarising the analysis |
| 11 | AI Assist | Live chat powered by Groq — ask questions about the data |

---

## 🤖 AI Assist Feature

The report includes a built-in AI chat interface at the bottom of the page.

**How to use:**
1. Get a free API key from [console.groq.com](https://console.groq.com)
2. Open `output/report.html` in your browser
3. Scroll to **AI Assist** (or click it in the left nav)
4. Paste your Groq API key → click **Connect**
5. Ask any question about the dataset, analysis, or findings

**Model:** `llama-3.3-70b-versatile` (via Groq — fast inference, free tier available)  
**Context:** The full dataset facts, KPIs, and analysis findings are baked into the system prompt, so answers are grounded in this exact report.

> ⚠️ Your API key is never stored or transmitted anywhere except directly to Groq's API from your browser.

---

## 📸 Report Preview

| Left Panel | Main Report | Right Panel |
|---|---|---|
| Sticky navigation with 11 sections + scroll-spy | Full EDA with charts, tables, KPIs, correlations | Student details + Project info |

---

## 📄 License

This project is submitted as an academic assignment.  
Dataset credit: [Abhinand — Kaggle](https://www.kaggle.com/datasets/abhinand05/crop-production-in-india)
