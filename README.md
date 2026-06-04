# 🛍️ Retail Sales — End-to-End Data Science Project

A complete, runnable data science project using a **synthetic Indian retail sales dataset** (2023–2024). Covers data generation, EDA, machine learning prediction, and RFM customer segmentation.

---

## 📁 Project Structure

```
retail_sales_project/
│
├── data/
│   ├── generate_data.py        ← Generates retail_sales.csv (5 000 rows)
│   └── retail_sales.csv        ← Auto-created on first run
│
├── notebooks/
│   ├── 01_exploratory_data_analysis.py
│   ├── 02_sales_prediction.py
│   └── 03_customer_segmentation.py
│
├── outputs/                    ← All charts & CSVs land here
│
├── .vscode/
│   └── launch.json             ← VS Code run configs
│
├── run_all.py                  ← One-click full pipeline
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

```bash
# 1. Clone / open folder in VS Code
# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the full pipeline
python run_all.py
```

Or run individual steps via **VS Code Run & Debug** (F5) using the pre-configured launch profiles.

---

## 📊 Dataset

| Column | Description |
|---|---|
| `order_id` | Unique order identifier |
| `date` | Order date (2023-01-01 → 2024-12-31) |
| `customer_id` | Customer ID (4 000 unique customers) |
| `product` | Product name |
| `category` | Electronics, Clothing, Groceries, etc. |
| `region` | North / South / East / West / Central |
| `channel` | Online / In-Store / Mobile App |
| `payment_method` | Credit Card, UPI, Cash, etc. |
| `unit_price` | Price per unit (₹) |
| `quantity` | Units purchased |
| `discount_pct` | Discount applied (%) |
| `revenue` | Net revenue (₹) |
| `cost` | Cost of goods (₹) |
| `profit` | Gross profit (₹) |

Seasonal weighting baked in: **Oct–Dec** (festive) and **Jun–Jul** (summer) are higher-volume periods.

---

## 🔬 Analysis Modules

### 1. Exploratory Data Analysis (`01_eda.py`)
- Monthly revenue trends
- Revenue & profit by category
- Sales channel share (pie chart)
- Region × Category heatmap
- Discount vs Profit scatter

### 2. Sales Prediction (`02_sales_prediction.py`)
- **Models**: Linear Regression, Ridge, Random Forest, Gradient Boosting
- **Metrics**: MAE, RMSE, R²
- Actual vs Predicted plot
- Feature importance (Random Forest)
- Residual analysis
- 6-month revenue forecast (exponential smoothing)

### 3. Customer Segmentation (`03_customer_segmentation.py`)
- **RFM Analysis** (Recency, Frequency, Monetary)
- Segments: Champions → Loyal → Potential → At-Risk → Lost
- K-Means clustering (Elbow method)
- PCA 2-D cluster visualisation

---

## 📈 Sample Outputs

All charts saved to `outputs/`:

| File | Description |
|---|---|
| `01_monthly_revenue.png` | 2-year revenue trend |
| `02_category_revenue.png` | Revenue by category |
| `03_profit_margin.png` | Profit margin % |
| `04_channel_distribution.png` | Channel revenue share |
| `05_region_heatmap.png` | Category × Region heatmap |
| `06_discount_profit.png` | Discount vs Profit scatter |
| `07_actual_vs_predicted.png` | ML model accuracy |
| `08_model_comparison.png` | R² comparison |
| `09_feature_importance.png` | RF feature importances |
| `10_residuals.png` | Residual analysis |
| `11_revenue_forecast.png` | 6-month forecast |
| `12_customer_segments.png` | RFM segments |
| `13_rfm_distributions.png` | R / F / M histograms |
| `14_elbow_curve.png` | K-Means elbow |
| `15_cluster_pca.png` | 2-D cluster view |
| `rfm_segments.csv` | Full RFM table |

---

## 🧰 Tech Stack

| Library | Purpose |
|---|---|
| `pandas` | Data wrangling |
| `numpy` | Numerical computation |
| `matplotlib` / `seaborn` | Visualisation |
| `scikit-learn` | ML models, clustering, PCA |
| `plotly` | (available for interactive charts) |

---

## 💡 Key Findings (typical run)

- **Electronics** drives the most revenue; **Beauty** has the highest margin
- **Online** channel leads in revenue share (~40 %)
- Random Forest achieves **R² ≈ 0.97** for order-level revenue prediction
- ~20 % of customers are "Champions" generating ~45 % of total revenue
- Festive season (Oct–Dec) accounts for ~35 % of annual sales
