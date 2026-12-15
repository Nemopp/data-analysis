# load the dataset
import pandas as pd
# import numpy as np

'''
ways to load dataset:
    1. using python in-built libraries & python API. 
    2. Import using pandas dataframe API. (recommended)
    3. Import using numpy API
'''
df = pd.read_csv(filepath_or_buffer="/Users/padhs/data-analysis/ecommerce_data.csv")

#print(df)
print(df.head(10))
print(df.columns)

# print datas in a column (do this for every colummn individually)
print(df["Return status approved, rejected, refunded"]) # enum (not_returned, approved, rejected, refunded)
# print(df.dtypes)
# 
print(df["State"])
print(df["Order Date"])
print(df["Product ID"])

# print(df.shape) # rows x columns


# print(returnID)
# print(df.index) # rows 

# clean data -> quality data 
'''
1. clean data types - look at the data & the data types. Figure if there should be any changes. ✅
2. Duplicate detection - allowed ? - handling duplicate valueses ✅
3. Incosistent formatting - fix capitalization, whitespace, texts ✅
4. Invalid Rules - Determined by your organization ✅
5. Handling Outliers - Detect unusually large order & profits. 
6. Logical inconsistencies - Generated data using faker. There will be lots of logical inconsistencies. Leave it as is. ✅
7. Category Standardization - standardize city, state, return status ✅
8. Date validation - DD/MM/YYYY, MM/DD/YYYY, YYYY/MM/DD✅, DD/MM/YY;00:00:00 - many companies prefer to store Datetime in unix epoch. many prefer their own standard timelines. 
9. Referential Integrity - Checking data integrity. Product ID  ✅
10. Biz. rule validation - validate profit margins, refunds & returns, discounting. ✅
'''

# Save as e_comm_revenue_cleaned.py
# no need tos save again because no changes were made here.

#whata