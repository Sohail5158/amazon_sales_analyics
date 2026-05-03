# 🛒 Amazon Sales Analytics

An exploratory data analysis (EDA) pipeline built with Python and Pandas on a real-world e-commerce sales dataset (500K+ transactions). Analyzes revenue, product performance, country-level sales, monthly trends, and customer behavior including returns.

## ✨ Features

- Total revenue calculation from raw transaction data
- Top 10 products by revenue
- Revenue breakdown by country
- Monthly revenue trend analysis
- Top VIP customers by spend
- Return/refund analysis with refund rate percentage

## 🛠 Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core scripting language |
| Pandas | Data loading, cleaning, analysis |
| Matplotlib | Data visualization / charts |
| OpenPyXL | Excel file reading |

## 📁 Project Structure

```
amazon-sales-analytics/
├── python_pipeline/
│   └── data_exploration.py    # Main EDA script
├── data/
│   └── ecommerce_sales.xlsx   # Source dataset (add locally)
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/amazon-sales-analytics.git
cd amazon-sales-analytics

# Install dependencies
pip install pandas matplotlib openpyxl

# Add your dataset to the data/ folder as ecommerce_sales.xlsx
# Then run the analysis
python python_pipeline/data_exploration.py
```

## 📊 Key Metrics Analyzed

- **Total Revenue** — Gross revenue across all transactions
- **Top 10 Products** — Highest revenue-generating products
- **Revenue by Country** — Geographic sales distribution
- **Monthly Revenue Trend** — Time-series revenue patterns
- **VIP Customers** — Top 10 customers by total spend
- **Refund Rate** — Return transaction volume and revenue impact

## 📄 Dataset

The dataset contains UK-based online retail transactions (2010–2011) with fields: `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`.

> ⚠️ The data file is excluded from this repo due to size. Download the [Online Retail dataset](https://archive.ics.uci.edu/ml/datasets/online+retail) from UCI ML Repository and place it in the `data/` folder.

## 💡 Skills Demonstrated

- Exploratory data analysis with Pandas
- Data cleaning (handling missing CustomerIDs, negative quantities)
- Revenue metric computation and aggregation
- Time-series trend analysis
- Bar and line chart visualization with Matplotlib

## 📄 License

MIT
