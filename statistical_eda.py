import pandas as pd
import numpy as np
from scipy import stats

# load dataset
df = pd.read_csv("/Users/padhs/data-analysis/e_comm_revenue_with_derived_columns.csv")

# print(df.head(10))

# test-1: T-test()
no_discount = df.loc[
    df["Discount per product ID (%age)"] == 0,
    "Profit"
]

with_discount = df.loc[
    df["Discount per product ID (%age)"] > 0,
    "Profit"
]

t_stat, p_value = stats.ttest_ind(
    no_discount,
    with_discount,
    equal_var=False # variance. For t-test, variance of both groups should be equal
)

print("T-statistic:", t_stat)
print("P-value:", p_value) # probability value

print("Average profit without discount:", no_discount.mean())
print("Average profit with discount:", with_discount.mean())

'''

mean profit = ?? total profit/total orders
Hypotheses:
    H0:(null hypothesis) -> giving discounts results in higher profits: mean profits are same
    H1:(alternate hypothesis) -> giving discounts doesn't in higher profits: mean profits are not same

    p-value <= 0.05 -> discard the null (H0) hypothesis & vice versa.

    our p-value == 0, so, we can say with 100% discount that we shouldn't give discounts.
'''

# test-2: chi-square test
# returns status approved, rejected, returned vs discount type

contingency_table = pd.crosstab(
    df["Discount Category"],
    df["Return status approved, rejected, refunded"] == "refunded")

print(contingency_table)

chi2, p_value, dof, expected = (
    stats.chi2_contingency(contingency_table)
)

print("Chi-square statistic:", chi2)
print("P-value:", p_value)
print("Degrees of freedom:", dof)

'''
Null(H0): both are independent
alternate(H1): both are not independent & they are associated with each other. They change with each other.
p<0.05 reject Null(H0) & vice versa
p=~0.45.

we reject the alternate hypothesis(H1)

we can't say that if we give more discounts, we get less returns. There is no associations of both of these categorical columns.
'''
