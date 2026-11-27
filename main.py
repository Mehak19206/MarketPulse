
import pandas as pd
import matplotlib.pyplot as plt
import os

# Locate the dataset
data_folder = "data"

files = os.listdir(data_folder)
excel_files = [file for file in files if file.endswith((".xlsx", ".xls"))]

if not excel_files:
    print("No Excel dataset found in the data folder.")
else:
    file_path = os.path.join(data_folder, excel_files[0])
    df = pd.read_excel(file_path)
    # Basic business overview
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_customers = df["Customer ID"].nunique()

    profit_margin = (total_profit / total_sales) * 100

    print("\n========== BUSINESS OVERVIEW ==========")

    print(f"Order period: {df['Order Date'].min().date()} to {df['Order Date'].max().date()}")
    print(f"Total orders: {total_orders}")
    print(f"Unique customers: {total_customers}")
    print(f"Total sales: {total_sales:,.2f}")
    print(f"Total profit: {total_profit:,.2f}")
    print(f"Overall profit margin: {profit_margin:.2f}%")

    print("\nProduct categories:")
    print(df["Category"].value_counts())

    print("\nSales and profit statistics:")
    print(df[["Sales", "Profit", "Discount", "Quantity"]].describe())

    from datetime import datetime

    # Check future order dates
    today = pd.Timestamp.today().normalize()

    future_orders = df[df["Order Date"] > today]

    # Check records with negative profit
    loss_records = df[df["Profit"] < 0]

    # Check invalid shipping dates
    invalid_shipping = df[df["Ship Date"] < df["Order Date"]]

    print("\n========== DATA QUALITY INVESTIGATION ==========")

    print(f"Future-dated records: {len(future_orders)}")
    print(f"Records with negative profit: {len(loss_records)}")
    print(f"Records with invalid shipping dates: {len(invalid_shipping)}")

    print("\nFuture-dated order examples:")
    print(future_orders[["Order ID", "Order Date", "Sales", "Profit"]].head())

    print("\nLoss-making record examples:")
    print(loss_records[["Product Name", "Sales", "Discount", "Profit"]].head())

    # Create a separate dataset for historical analysis
    analysis_df = df[df["Order Date"] <= today].copy()

    print("\n========== DATA CLEANING SUMMARY ==========")

    print(f"Original records: {len(df)}")
    print(f"Records excluded (future dates): {len(future_orders)}")
    print(f"Records retained for analysis: {len(analysis_df)}")

    print("\nDate range after filtering:")
    print(analysis_df["Order Date"].min().date(), "to",
          analysis_df["Order Date"].max().date())

    print("\nNegative-profit records retained:",
          (analysis_df["Profit"] < 0).sum())

    # Category-wise business performance
    category_analysis = analysis_df.groupby("Category").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Average_Discount=("Discount", "mean")
    )

    category_analysis["Profit_Margin"] = (
        category_analysis["Total_Profit"] /
        category_analysis["Total_Sales"] * 100
    )

    category_analysis = category_analysis.sort_values(
        by="Total_Sales", ascending=False
    )

    print("\n========== CATEGORY PERFORMANCE ==========")
    print(category_analysis.round(2).to_string())

    # Discount impact analysis
    discount_analysis = analysis_df.groupby("Category").agg(
        Average_Discount=("Discount", "mean"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Average_Profit=("Profit", "mean")
    )

    discount_analysis["Profit_Margin"] = (
        discount_analysis["Total_Profit"] /
        discount_analysis["Total_Sales"] * 100
    )

    print("\n========== DISCOUNT IMPACT ANALYSIS ==========")
    print(discount_analysis.round(2).to_string())

    # Compare profit across discount levels
    analysis_df["Discount_Band"] = pd.cut(
        analysis_df["Discount"],
        bins=[-0.001, 0, 0.10, 0.20, 0.30, 1],
        labels=["No Discount", "1-10%", "11-20%", "21-30%", "Above 30%"]
    )

    discount_profit = analysis_df.groupby(
        "Discount_Band", observed=False
    ).agg(
        Records=("Profit", "count"),
        Average_Profit=("Profit", "mean"),
        Total_Profit=("Profit", "sum")
    )

    print("\n========== PROFIT BY DISCOUNT BAND ==========")
    print(discount_profit.round(2).to_string())

    # Visualize average profit across discount bands
    plt.figure(figsize=(9, 5))
    plt.bar(
        discount_profit.index.astype(str),
        discount_profit["Average_Profit"]
    )
    plt.axhline(y=0, linestyle="--")
    plt.title("Average Profit Across Discount Bands")
    plt.xlabel("Discount Band")
    plt.ylabel("Average Profit")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig("outputs/discount_vs_profit.png", dpi=300)
    plt.show()
    plt.close()

    print("\nDiscount analysis chart saved in the outputs folder.")

    # Monthly sales and profit trends
    analysis_df["Year_Month"] = (
        analysis_df["Order Date"].dt.to_period("M")
    )

    monthly_analysis = analysis_df.groupby("Year_Month").agg(
        Monthly_Sales=("Sales", "sum"),
        Monthly_Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique"),
        Units_Sold=("Quantity", "sum")
    )

    print("\n========== MONTHLY SALES AND PROFIT TRENDS ==========")
    print(monthly_analysis.round(2).to_string())

    # Identify the best and weakest months
    best_sales_month = monthly_analysis["Monthly_Sales"].idxmax()
    best_profit_month = monthly_analysis["Monthly_Profit"].idxmax()
    weakest_profit_month = monthly_analysis["Monthly_Profit"].idxmin()

    print("\n========== MONTHLY PERFORMANCE HIGHLIGHTS ==========")
    print(f"Highest sales month: {best_sales_month}")
    print(f"Highest profit month: {best_profit_month}")
    print(f"Lowest profit month: {weakest_profit_month}")

    # Create folder for visualizations
    os.makedirs("outputs", exist_ok=True)

    # Monthly sales trend
    monthly_dates = monthly_analysis.index.to_timestamp()

    plt.figure(figsize=(12, 5))
    plt.plot(monthly_dates, monthly_analysis["Monthly_Sales"], marker="o")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("outputs/monthly_sales_trend.png", dpi=300)
    plt.show()
    plt.close()

    # Monthly profit trend
    plt.figure(figsize=(12, 5))
    plt.plot(monthly_dates, monthly_analysis["Monthly_Profit"], marker="o")
    plt.axhline(y=0, linestyle="--")
    plt.title("Monthly Profit Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Profit")
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("outputs/monthly_profit_trend.png", dpi=300)
    plt.show()
    plt.close()

    print("\nTwo monthly trend charts saved in the outputs folder.")
        # City-wise sales and profit analysis
    city_analysis = analysis_df.groupby("City").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )

    city_analysis = city_analysis.sort_values(
        by="Total_Sales", ascending=False
    )

    print("\n========== TOP 10 CITIES BY SALES ==========")
    print(city_analysis.head(10).round(2).to_string())

    print("\n========== TOP 10 CITIES BY PROFIT ==========")
    print(
        city_analysis.sort_values(
            by="Total_Profit", ascending=False
        ).head(10).round(2).to_string()
    )

    # Visualize top 10 cities by sales
    top_cities = city_analysis.head(10).sort_values(
        by="Total_Sales", ascending=True
    )

    plt.figure(figsize=(10, 6))
    plt.barh(top_cities.index, top_cities["Total_Sales"])
    plt.title("Top 10 Cities by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("City")
    plt.tight_layout()
    plt.savefig("outputs/top_10_cities_by_sales.png", dpi=300)
    plt.show()
    plt.close()

    print("\nCity-wise sales chart saved in the outputs folder.")

    # Product-wise performance analysis
    product_analysis = analysis_df.groupby("Product Name").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum")
    )

    print("\n========== TOP 10 PRODUCTS BY SALES ==========")
    print(
        product_analysis.sort_values(
            by="Total_Sales", ascending=False
        ).head(10).round(2).to_string()
    )

    print("\n========== TOP 10 PRODUCTS BY PROFIT ==========")
    print(
        product_analysis.sort_values(
            by="Total_Profit", ascending=False
        ).head(10).round(2).to_string()
    )

    # Visualize top 10 products by sales
    top_products = product_analysis.sort_values(
        by="Total_Sales", ascending=False
    ).head(10).sort_values(by="Total_Sales", ascending=True)

    plt.figure(figsize=(11, 6))
    plt.barh(top_products.index, top_products["Total_Sales"])
    plt.title("Top 10 Products by Sales")
    plt.xlabel("Total Sales")
    plt.ylabel("Product")
    plt.tight_layout()
    plt.savefig("outputs/top_10_products_by_sales.png", dpi=300)
    plt.show()
    plt.close()

    print("\nProduct sales chart saved in the outputs folder.")

    # Automated business insights
    print("\n========== KEY BUSINESS INSIGHTS ==========")

    best_category = category_analysis["Total_Profit"].idxmax()
    best_margin_category = category_analysis["Profit_Margin"].idxmax()
    weakest_category = category_analysis["Profit_Margin"].idxmin()

    best_city = city_analysis["Total_Sales"].idxmax()
    best_product = product_analysis["Total_Sales"].idxmax()

    worst_discount_band = discount_profit["Average_Profit"].idxmin()

    print(
        f"Most profitable category: {best_category} "
        f"(Profit: {category_analysis.loc[best_category, 'Total_Profit']:,.2f})"
    )

    print(
        f"Highest profit margin category: {best_margin_category} "
        f"({category_analysis.loc[best_margin_category, 'Profit_Margin']:.2f}%)"
    )

    print(
        f"Lowest profit margin category: {weakest_category} "
        f"({category_analysis.loc[weakest_category, 'Profit_Margin']:.2f}%)"
    )

    print(
        f"Highest sales city: {best_city} "
        f"(Sales: {city_analysis.loc[best_city, 'Total_Sales']:,.2f})"
    )

    print(
        f"Highest sales product: {best_product} "
        f"(Sales: {product_analysis.loc[best_product, 'Total_Sales']:,.2f})"
    )

    print(
        f"Least profitable discount band: {worst_discount_band} "
        f"(Average Profit: {discount_profit.loc[worst_discount_band, 'Average_Profit']:,.2f})"
    )

    print("\nRECOMMENDATION:")
    print(
        f"Review the profitability of {weakest_category} "
        "and reassess pricing and discount strategies."
    )

    # Load the dataset
    df = pd.read_excel(file_path)

    print("\n========== MARKETPULSE: DATA INSPECTION ==========")

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nFirst Five Records:")
    print(df.head())

    print("\nDataset Information:")
    df.info()

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:")
    print(df.duplicated().sum())
