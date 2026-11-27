# MarketPulse — Sales Data Analysis & Business Insights

**MarketPulse** is a Python-based sales analytics project that explores retail transaction data to identify sales trends, evaluate profitability, understand discount patterns, and uncover business performance insights.

The project uses the Sample Superstore dataset and combines data cleaning, exploratory data analysis, business metrics, and data visualization to transform raw sales records into actionable findings.

## Project Objectives

- Analyze overall sales and profitability.
- Evaluate performance across product categories.
- Investigate the relationship between discounts and profit.
- Identify monthly sales and profit trends.
- Compare city-wise and product-wise performance.
- Generate automated business insights and recommendations.

## Technologies Used

- Python
- Pandas — data manipulation and analysis
- NumPy — numerical operations
- Matplotlib — data visualization
- OpenPyXL / xlrd — Excel data handling

## Project Structure

```text
MarketPulse/
│
├── data/
│   └── Sample - Superstore.xlsx
│
├── outputs/
│   ├── monthly_sales_trend.png
│   ├── monthly_profit_trend.png
│   ├── top_10_cities_by_sales.png
│   ├── top_10_products_by_sales.png
│   └── discount_vs_profit.png
│
├── main.py
└── README.md
```

## Key Features

### 1. Data Loading and Quality Assessment
- Loads retail transaction data from an Excel workbook.
- Examines dataset dimensions, column information, and data types.
- Checks for missing values and duplicate records.
- Identifies future-dated transactions and invalid shipping dates.
- Retains legitimate loss-making transactions for profitability analysis.

### 2. Business Performance Overview
Calculates:
- Total sales and total profit.
- Overall profit margin.
- Number of unique orders and customers.
- Average sales and order-related statistics.

### 3. Category Performance Analysis
Compares Furniture, Office Supplies, and Technology using:
- Total sales.
- Total profit.
- Units sold.
- Unique orders.
- Average discount.
- Profit margin.

### 4. Discount and Profitability Analysis
Groups transactions into discount bands to investigate how profitability varies across different discount levels.

The analysis helps identify discount ranges associated with weaker or negative average profit.

### 5. Monthly Sales and Profit Trends
Examines monthly performance to identify:
- Highest sales month.
- Highest profit month.
- Lowest profit month.
- Changes in sales and profitability over time.

### 6. City-wise Performance
Ranks cities by total sales and total profit to identify important geographic markets.

### 7. Product-wise Performance
Identifies the top-performing products by sales and profit.

### 8. Automated Business Insights
Generates a summary of important findings, including the most profitable category, highest-margin category, weakest-margin category, leading city, leading product, and least profitable discount band.

## Visualizations

The project generates five visualizations:

| Visualization | Purpose |
|---|---|
| Monthly Sales Trend | Tracks monthly revenue patterns |
| Monthly Profit Trend | Examines monthly profitability |
| Top 10 Cities by Sales | Compares leading cities |
| Top 10 Products by Sales | Highlights leading products |
| Average Profit Across Discount Bands | Examines discount-related profitability patterns |

All charts are automatically saved in the `outputs/` directory.

## Data Handling and Methodology

The original dataset is preserved, while a separate analysis dataset is created for historical analysis.

Transactions with order dates later than the execution date are excluded from historical trend analysis. Valid negative-profit transactions are retained because they represent genuine business losses rather than invalid data.

The analysis uses descriptive statistics, grouping, aggregation, sorting, and visual exploration.

**Interpretation note:** Relationships between discount levels and profitability indicate associations, not necessarily direct causation. In addition, the latest month may be incomplete and should be interpreted accordingly.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/MarketPulse.git
cd MarketPulse
```

### 2. Install dependencies

```bash
pip install pandas numpy matplotlib openpyxl xlrd
```

### 3. Add the dataset

Place the Sample Superstore Excel workbook inside the `data/` folder.

### 4. Run the program

```bash
python main.py
```

The analysis results will appear in the terminal, and visualizations will be generated in the `outputs/` directory.

## Dataset

**Dataset:** Sample Superstore

**Source:** Tableau Sample Data

The dataset contains retail transaction information, including order dates, customer details, geographic information, product categories, sales, quantities, discounts, and profits.

## Key Learning Outcomes

- Practical data cleaning and preprocessing.
- Exploratory data analysis using Pandas.
- Business-oriented metric calculation.
- Grouping and aggregation of transactional data.
- Data visualization using Matplotlib.
- Interpreting profitability and sales patterns.
- Translating analytical results into business recommendations.

## Future Improvements

- Interactive sales dashboard using Streamlit.
- Regional and customer-segment analysis.
- Advanced sales forecasting.
- Product-level profitability comparisons.
- More detailed seasonal trend analysis.

---

**Project:** MarketPulse  
**Domain:** Data Analytics | Business Intelligence  
**Language:** Python

## Key Business Findings

The historical analysis produced several interesting observations:

### Category Performance

- **Technology** generated the highest total sales (814,813.21) and total profit (140,234.39).
- **Office Supplies** achieved the highest profit margin at 17.72%.
- **Furniture** had a comparatively low profit margin of 2.68%, despite generating substantial sales.

### Discount and Profitability

- Transactions with no discount recorded an average profit of 67.15.
- The 21–30% discount band recorded an average loss of 46.56.
- Discounts above 30% recorded an average loss of 103.79.

This suggests an association between higher discount levels and weaker profitability in the analyzed transactions.

### Monthly Performance

- November 2026 recorded the highest monthly sales in the available historical analysis, although it was an incomplete month at the time of analysis.
- December 2025 recorded the highest monthly profit.
- January 2024 recorded the lowest monthly profit.

### Data Quality and Historical Filtering

- Original dataset: 10,194 records.
- Future-dated transactions excluded from historical analysis: 511.
- Records retained for historical analysis: 9,683.
- Valid loss-making transactions were retained rather than incorrectly removed.

These findings demonstrate why sales volume alone is not sufficient to evaluate business performance: profitability and discount strategy also matter.