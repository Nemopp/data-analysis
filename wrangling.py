# data wranglig
#
'''
1. Filtering & Sorting (Excel also) - what products where bought on 2025-10-11 x/500 ? what were those product ?
2. Creating Derived columns ✅
3. Grouping & Aggregation using groupby()
4. Merging customer, product & order tables. - SQL Join
5. Pivoting & reshaping dataset - Excel pivot tables
6. Date transformation - epoch, UTC, LocalTime
7. Binning customers into spending segments - cohort analysis ✅
8. Creating customer level metrics AOV, purchase frequency✅, LTV
'''

# filtering columns in pandas
import pandas as pd
import numpy as np

df = pd.read_csv("/Users/padhs/data-analysis/ecommerce_data.csv")

# print(df.loc[df["Order Date"] == "2025-10-11"])

# print(df["Order Date"][df["Order Date"] == "2025-10-11"])

# print(df.loc[(df["Order Date"] == "2025-10-11") & (df["Product Name"] == "Shawl"), ["Name", "Product ID"]])

'''
one_d_arr = [6, 7, 4, 6]


print(one_d_arr[2]) 4
two_d_arr = [[1, 2, 3],         two_d_arr = [[1,2,3],[2,5,6],]
            [2, 5, 6],
            [2, 7, 8]]

print(two_d_arr[1,2])

condition 1 || condition 2

true    OR      true  -> true
False   OR      True -> True
False   OR      False -> False

'''

# convert the amount-product pricing to gross revenue:
df["Gross Revenue"] = df["Amount - Product Pricing"]

# discount ammount (derived field)
df["Discount Amount"] =(df["Gross Revenue"] - df["Discounted price"])

# profit margin:
df["Profit Margin (%age)"] = (df["Profit"]/df["Revenue"])*100

# product cost:
df["Unit Cost"] = df["Revenue"] - df["Profit"]

# Discount categories (derived field)
# maybe according to the organization, 30-45% discount comes under high discounting category & 10-22% comes under low discounting & 23-29% is medium discounting. <10% is very low discounting

df["Discount Category"] = pd.cut(
    df["Discount per product ID (%age)"],
    bins=[-1, 0, 10, 20, 40],
    labels=["No Discount", "low", "medium", "high"]
)

#print(df.columns)

df["Purchase Frequency"] = df.groupby("Customer ID")["Revenue"].transform("size")

# Determine customer repeat purchases
df["Customer Type"] = np.where(
    df["Purchase Frequency"] > 1,
    "Repeat Customer",
    "One-Time Customer"
)
print(df)


# save the dataset with derived columns:
df.to_csv("e_comm_revenue_with_derived_columns.csv")