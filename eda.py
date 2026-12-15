# Exploratory Data Analysis on E-commerce dataset
'''
Analysis area	Business questions
Univariate	How are order values and discounts distributed?
Bivariate	Do higher discounts correspond to higher revenue?
Multivariate	How do discount, product category and customer segment relate to profit?
Customer behavior	Do high-discount customers purchase more frequently?
Profitability	Which products generate revenue but poor margins?
Returns	Are discounted products returned more frequently?
Time series	How do monthly revenue and profit change?
Statistical analysis	Are observed differences statistically meaningful?
'''

import pandas as pd
import numpy as np
import matplotlib.pyplot as pyplt
import scipy as sp
import seaborn as sb
import plotly.express as px

# load dataset
df = pd.read_csv("/Users/padhs/data-analysis/e_comm_revenue_with_derived_columns.csv")

print(df)
print(df.columns)


# initial inspections - eyeballing the dataset
# 1. missing values

print(df.isna()) # this will tell you if you have any null values in your dataset.
print(df.isna().sum()) # how many nulls in a column (na <= 10% data)

print(df.isna().isna()) # total null values / 1M *100

print(df.isna().mean()*100) # <= 10

# 2. duplicate
print(df.duplicated().sum())

# 3. Distributions
# 3.1 Revenue distribution

pyplt.figure(
    figsize=(14, 8)
)

sb.histplot(
    data=df,
    x="Revenue",
    bins=50,
    color="steelblue"
)

pyplt.title("Revenue Distribution")
pyplt.xlabel("Revenue")
pyplt.ylabel("Transactions")
pyplt.show()

# 3.2 Discount frequency
pyplt.figure(
    figsize=(14, 8)
)
sb.countplot(
    data=df,
    x="Discount per product ID (%age)",
    color="steelblue"
)

pyplt.title("Discount frequency distribution")
pyplt.xlabel("Discount (%)")
pyplt.ylabel("Transactions")
pyplt.tight_layout()
pyplt.show()

'''
From the figure it is extremely clear that we do not increase revenue when the discount given has been more than 15%. To actually increase the revenue we should decrease the frequency of discounts given and if we are giving any discount it should be in the range of 10 to 15.
'''

# 3.3 profit distribution
pyplt.figure(
    figsize=(14, 8)
)
sb.boxplot(
    y=df["Profit"],
    color="steelblue"
)

pyplt.title("Profit Distribution & Outliers")
pyplt.xlabel("Profit")
pyplt.tight_layout()
pyplt.show()

# 3.4 bivariable EDA (comparing 2 variables - correlations)
# 3.4.1 Discount vs profit - let's see if giving more discounts results into more profits

pyplt.figure(
    figsize=(14, 8)
)

sb.boxplot(
    data=df,
    x="Discount per product ID (%age)",
    y="Profit",
    showfliers=True             # Ask ChatGPT what this means.
)
pyplt.title("Profit distribution by discount %age")
pyplt.xlabel("Discount %age/product ID")
pyplt.ylabel("Profit")
pyplt.show()

# 3.4.2 Discount vs average renvenue & profit - groupby

discount_analysis = (
    df.groupby("Discount per product ID (%age)")
    .agg(
        Transactions=("Revenue", "size"),
        Total_Revenue=("Revenue", "sum"),
        Average_Revenue=("Revenue", "mean"),
        Average_Profit=("Profit", "mean"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

print(discount_analysis.columns)
print(discount_analysis.head(8))

'''
This is the discount_analysis:
    Discount per product ID (%age)  Transactions  ...  Average_Profit  Total_Profit
 0                               0        400626  ...      232.350118   93085498.42
 1                               5         80117  ...      200.143567   16034902.14
 2                              10        140152  ...      169.506397   23756660.50
 3                              15        118941  ...      136.356801   16218414.29
 4                              20        120162  ...      104.972232   12613673.40
 5                              25         70087  ...       72.881657    5108056.70
 6                              30         49784  ...       41.183788    2050293.68
 7                              40         20131  ...      -22.456591    -452073.64

 we can clearly see that our average profit at 40% is at a negative ~22 which means we incur losses when we give 40% discounts to customers. Along with the face that only ~20k orders are placed at 40% discount which might mean that people disvalue the product when discounted at ~40% or higher. Clear suggestion: Never sell items at >= 40% discount.
'''
pyplt.figure(figsize=(10, 5))

sb.lineplot(
    data=discount_analysis,
    x="Discount per product ID (%age)",
    y="Average_Profit",
    marker="o"
)

pyplt.title("Average Profit by Discount Percentage")
pyplt.xlabel("Discount (%)")
pyplt.ylabel("Average Profit (₹)")
pyplt.tight_layout()
pyplt.show()

# 3.4.3 revenue vs profit
revenue_profit_df = df.sample(
    n=max(10000, len(df)),
    random_state=42
)

print(revenue_profit_df.head(5))
print(revenue_profit_df.columns)

pyplt.figure(
    figsize=(14, 8)
)

sb.scatterplot(
    data=revenue_profit_df,
    x="Revenue",
    y="Profit",
    alpha=0.3,
    s=15
)

pyplt.title("Revenue vs Profit")
pyplt.xlabel("Revue")
pyplt.ylabel("Profit")
pyplt.tight_layout()
pyplt.show()

'''
Yes High revenue products mostly always generate more profits & lesser revenue products are seen incurring losses but not all of them.
'''

# 3.5 multivariate analysis
# 3.5.1 Revenue, Profit & Discount Category

rev_pro_dis_sample_df = df.sample(
    n=min(10000, len(df)),
    random_state=42
)
pyplt.figure(figsize=(14, 8))

sb.scatterplot(
    data=rev_pro_dis_sample_df,
    x="Revenue",
    y="Profit",
    hue="Discount Category", # color is Discount Category. (color intensity based on discount % bins)
    alpha=0.5
)
pyplt.title("Revenue vs Profit Across Discount Categories")
pyplt.xlabel("Revenue (₹)")
pyplt.ylabel("Profit (₹)")
pyplt.tight_layout()
pyplt.show() #

'''
We can infer from the scatterplot clearly that most of the high discount order/transactions/sales are loss making & the order which are profitable & bring in revenue are mostly no discount or low discount products.

observation 2: medium discounted products barely show any profit.
'''

# 3.5.2 correlation matrix - heatmap

numeric_cols = [
    "Gross Revenue",
    "Discount per product ID (%age)",
    "Discount Amount",
    "Revenue",
    "Profit",
    "Profit Margin (%age)",
    "Purchase Frequency"
]

corr_matrix = df[numeric_cols].corr() # 2d array

pyplt.figure(figsize=(14, 8))

sb.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0
)

pyplt.title("Correlation Matrix")
pyplt.tight_layout()
pyplt.show()

# 3.6 customer behavior
# 3.6.1 Customer level data
customer_df = (df.groupby("Customer ID").agg(
    Orders= ("Revenue", "size"),
    TotalRevenue= ("Revenue", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Discount=("Discount per product ID (%age)", "mean"),
    First_Purchase=("Order Date", "min"),
    Last_Purchase=("Order Date", "max")
).reset_index())

customer_df["AOV"] = (customer_df["TotalRevenue"]/customer_df["Orders"])

customer_df["Customer Type"] = np.where(
    customer_df["Orders"] > 1,
    "Repeat Customer",
    "One-Time Customer"
)

# 3.6.2 Purchase Frequency analysis
pyplt.figure(figsize=(10, 5))

sb.histplot(
    data=customer_df,
    x="Orders",
    bins=30
)

pyplt.title("Customer Purchase Frequency")
pyplt.xlabel("Number of Orders")
pyplt.ylabel("Number of Customers")
pyplt.tight_layout()
pyplt.show()

# repeat vs one-time customer profitability
customer_summary = (
    customer_df.groupby("Customer Type")
    .agg(
        Customers=("Customer ID", "size"),
        Avg_Revenue=("TotalRevenue", "mean"),
        Avg_Profit=("Total_Profit", "mean"),
        Avg_AOV=("AOV", "mean")
    )
    .reset_index()
)

print(customer_summary)

sb.barplot(
    data=customer_summary,
    x="Customer Type",
    y="Avg_Profit"
)

pyplt.title("Average Customer Profit by Customer Type")
pyplt.ylabel("Average Profit (₹)")
pyplt.tight_layout()
pyplt.show()

'''
we see that we get more profits from repeat customers instead of one-time customers.
'''

# 3.7 Product Profitability EDA
# 3.7.1 top 10 products by profit

product_df = (
    df.groupby(["Product ID", "Product Name"])
    .agg(
        Orders=("Revenue", "size"),
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
)

product_df["Profit Margin (%)"] = np.where(
    product_df["Total_Revenue"] > 0,
    product_df["Total_Profit"]
    / product_df["Total_Revenue"] * 100,
    np.nan
)
top_products = product_df.nlargest(
    10, "Total_Profit"
)
pyplt.figure(figsize=(12, 6))
sb.barplot(
    data=top_products,
    x="Total_Profit",
    y="Product Name"
)
pyplt.title("Top 10 Most Profitable Products")
pyplt.xlabel("Total Profit (₹)")
pyplt.ylabel("Product")
pyplt.tight_layout()
pyplt.show()


# 3.7.2 top loss making products
loss_products = product_df[product_df["Total_Profit"] < 0].sort_values("Total_Profit")

print(loss_products.head(10))

top_loss_products = loss_products.nsmallest(10, "Total_Profit")
# we need to handle negative values here.

pyplt.figure(figsize=(14, 8))

sb.barplot(
    data=top_loss_products,
    x="Total_Profit",
    y="Product Name"
)
pyplt.title("Top 10 Most Loss making Products")
pyplt.xlabel("Total Loss (₹)")
pyplt.ylabel("Product")
pyplt.tight_layout()
pyplt.show()

# 3.8 Product Return analysis
# 3.8.1 Return status distribution

# print(df["Revenue status approved, rejected, refunded"].value_counts())

pyplt.figure(figsize=(14, 8))

sb.countplot(
    data=df,
    x="Return status approved, rejected, refunded",
    order=df["Return status approved, rejected, refunded"].value_counts().index
)
pyplt.title("Distribution of Return Status")
pyplt.xlabel("Return Status")
pyplt.ylabel("Transactions")
pyplt.tight_layout()
pyplt.show()

# 3.8.2 Return rate by Discount category
return_analysis_df = (df.groupby("Discount Category", observed=True).agg(
    Transactions=("Is Returned", "size"),
    Returns=("Is Returned", "sum"),
    Return_Rate=("Is Returned", "mean"),
    Refund_Rate=("Is Refunded", "mean")
).reset_index())

return_analysis_df["Return_Rate"] *= 100
return_analysis_df["Refund_Rate"] *= 100

print(return_analysis_df)

sb.barplot(
    data=return_analysis_df,
    x="Discount Category",
    y="Return_Rate"
)

pyplt.title("Return Rate by Discount Category")
pyplt.ylabel("Return Rate (%)")
pyplt.tight_layout()
pyplt.show()

''' enum
Categoricals are a special pandas data type (category) for columns that hold a limited, fixed set of possible values, like sizes (“S”, “M”, “L”), days of the week or ratings. A categorical column stores two things:

- The categories: every value the column is allowed to have, decided in advance.

- The data: the values that actually show up in your rows.

The two don’t have to match. You can say a column’s categories are “S”, “M” and “L” even if your data only contains “S” and “L”.

df = pd.DataFrame({

    "size": pd.Categorical(["S", "L", "S"], categories=["S", "M", "L"]),

    "sales": [10, 20, 30],

})

Here “M” is a valid category, but no row actually has it. It is unobserved.

What the observed line means

When you group by a categorical column, pandas has to decide whether unobserved categories like “M” get a row in the result:

observed=True (the default): you only get groups for values that actually appear in your data.

df.groupby("size", observed=True)["sales"].sum()

# size

# S    40

# L    20

observed=False: you get a group for every category, including empty ones.

df.groupby("size", observed=False)["sales"].sum()

# size

# S    40

# M     0

# L    20

“This only applies if any of the groupers are Categoricals” means that if you group by a normal column, like plain strings or numbers, this setting does nothing. A normal column has no list of possible values beyond the ones in the data, so there’s nothing unobserved to show.

Why it matters

- observed=False is useful when you want every category in your output, even with zero counts. For example, a report should show all 12 months even if one month had no sales.

- observed=True is safer for performance. If you group by several categorical columns, observed=False creates every possible combination. With three columns of 100 categories each, that’s up to 1,000,000 groups, most of them empty.

As the page notes, the default changed to True in pandas 3.0. If you have older code that relied on empty categories showing up, it now needs observed=False set explicitly.
'''

# 3.9 Time series
# 3.9.1 Monthly revenue & profit

monthly_df = (
    df.groupby("Order Month")
    .agg(
        Revenue=("Revenue", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Revenue", "size")
    )
    .reset_index()
)
monthly_df["Order Month"] = (monthly_df["Order Month"].dt.to_timestamp())

pyplt.figure(figsize=(14, 8))

pyplt.plot(
    monthly_df["Order Month"],
    monthly_df["Revenue"],
    marker="o",
    label="Revenue"
)

pyplt.plot(
    monthly_df["Order Month"],
    monthly_df["Profit"],
    marker="o",
    label="Profit"
)

pyplt.title("Monthly Revenue and Profit Trends")
pyplt.xlabel("Month")
pyplt.ylabel("Amount (₹)")
pyplt.legend()
pyplt.xticks(rotation=45)
pyplt.tight_layout()
pyplt.show()

# 3.9.2 Year on year performance 
yearly_df = (df.groupby("Order Year").agg(
    Revenue=("Revenue", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Orders", "size")
).reset_index())

print(yearly_df)

pyplt.figure(figsize=(14, 8))

pyplt.plot(
    yearly_df,
    marker="o",
    label="YoY growth"
)

pyplt.title("Year-on-Year Revenue & Profits")
'''
pyplt.xlabel()
pyplt.ylabel()
pyplt.savefig("yoy_growth", dpi=480)
pyplt.show()

'''

#save outputs:
customer_df.to_csv("customer_analysis.csv", index=False)
product_df.to_csv("product_analysis.csv", index=False)
discount_analysis.to_csv("discount_analysis.csv", index=False)
monthly_df.to_csv("monthly_analysis.csv", index=False)

# to save a chart
# pyplt.savefig("title", dpi=300)