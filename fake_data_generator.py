# import packages
#from __future__ import annotations

import os
from pathlib import Path
import numpy as np
import pandas as pd
from faker import Faker

ROW_COUNT = int(os.environ.get("ROW_COUNT", "1000000"))
SEED = int(os.environ.get("SEED", "42"))
OUTPUT_PATH = Path(__file__).resolve().parent / "ecommerce_data.csv"


'''
faker = Faker() -> initialization.
Objective of this script:
    1. Generate fake data using Faker() library.
    2. Use pandas library to create a dataframe. (dataframe is a datastructure)
    3. Export the dataframe to csv

                    (These are binary numbers)
    1 bit ==> 0 or 1
    2 bits ==> 00, 01, 10, 11
    3 bits ===> 000, 001, 010, 011, 100, 11 .....
    4 bits ===> 0000, 0001 ......
    8 bits ===> 00000000, 00000001,  -> 1 byte of data
    ....

    256 bits (very large piece of text information can be stored.)

    8gb
    1gb = 1024mb = 1024*1024kb = 1024*1024*1000 bytes = 1024*1024*1000*8 bits
    1mb = 1024kb

    256 bits.
    1byte = 8bits -> kb, mb, gb, tb, pb, eb, ......

    how do you write 2 in binary ? -> homework (decimal to binary conversion & vice versa)

    int x = 10; -> cpp, c,
    x = 1.55 //errror

    x = 10 -> python x: int

    x = 2.3 -> python x: float
'''
# def generate_data(ROW_COUNT, SEED):
def generate_data(row_count: int = ROW_COUNT, seed: int = SEED) -> pd.DataFrame:
    """Return synthetic order-line data with customer and product cohorts."""

    #if row_count < 1:
        #raise ValueError("row_count must be at least 1")

    # bit operations
    rng = np.random.default_rng(seed) # seed = 42 #bitgenerator

    Faker.seed(seed)            # go through faker documentation
    fake = Faker("en_IN")           # Initialization with locality

    '''
        cohort -> a certain similar group of people -> chatGPT
        LTV -> Lifetime value -> chatGPT
    '''

    # Customers recur across orders, enabling cohort and LTV analysis. -> customer pool.
    customer_count = max(1, min(row_count, row_count // 8)) # max(1, 1M//8) -> 1M//8 (125000)
    names = [fake.name() for _ in range(customer_count)] #125000
    emails = [f"customer_{i:07d}@example.com" for i in range(customer_count)]
    # 07d is a Faker formatter that tells faker:
        # fill empty spaces with 0
        # 7 characters wide
        # d means a whole number integer
    # emails = ["customer_riya0pr@example.com"]
    #
    # for i in range (10):
        # print (i) 0, 1, 2, ........... 9
    # for _ in range(10):
        # print(_) --> error
    phones = [f"9{rng.integers(100000000, 999999999)}" for _ in range(customer_count)]
    cities = [fake.city() for _ in range(customer_count)]
    states = [fake.state() for _ in range(customer_count)]
    pincodes = [str(fake.random_int(100000, 999999)) for _ in range(customer_count)]

    # faker has a limitation: Doesn't guarantee pincoding generation for same city & state

    products = 500 # (product pool)
    product_categories = [
        "Shirt", "Phone", "Chair", "Bag", "Mixer", "Book", "Table", "Pants",
        "Shawl", "Hair Clip", "Earring", "Necklace", "Bracelet", "Watch",
        "Sunglasses", "Wallet", "Backpack", "Suitcase", "Sneakers", "Sandals",
        "Jacket", "Dress", "Jeans", "Sweater", "Scarf", "Cap", "Belt",
        "Laptop", "Tablet", "Headphones", "Speaker", "Camera", "Keyboard",
        "Mouse", "Monitor", "Charger", "Power Bank", "Smartwatch", "Television",
        "Refrigerator", "Microwave", "Toaster", "Blender", "Cookware Set",
        "Water Bottle", "Mug", "Dinner Set", "Bedsheet", "Pillow", "Lamp",
        "Bookshelf", "Sofa", "Desk", "Plant Pot", "Toy", "Board Game",
        "Notebook", "Pen Set", "Skincare Set", "Shampoo", "Perfume", "Towel",
        "Yoga Mat", "Dumbbell", "Pet Bed", "Pet Toy", "Car Organizer",
        "Storage Box", "Umbrella", "Lunch Box", "Art Supplies", "Gift Set",
    ]
    # Faker's word provider is finite. The index guarantees unique product
    # names, while Faker still supplies a random word for each product.
    product_names = [
        f"{fake.word().title()} {product_categories[i % len(product_categories)]} {i + 1:04d}"
        for i in range(products) # prod_000567 -> ❌ prod_000499
    ]
    product_ids = [f"prod_{i:06d}" for i in range(products)] # (prod_ad8309sdf)
    sku_ids = [f"SKU-{i:08d}" for i in range(products)] # (SKU-aslkdfj)

    customer_id = rng.integers(0, customer_count, row_count)
    product_id = rng.integers(0, products, row_count)
    base_price = np.round(rng.lognormal(mean=6.2, sigma=0.75, size=row_count), 2) # explain me tomorrow how this algo works
    discount_pct = rng.choice([0, 5, 10, 15, 20, 25, 30, 40], row_count,
                              p=[.40, .08, .14, .12, .12, .07, .05, .02]) # max discount = 40%
    discounted_price = np.round(base_price * (1 - discount_pct / 100), 2)
    unit_cost = base_price * rng.uniform(.42, .82, row_count)
    
    returned = rng.random(row_count) < .08 # bit generator
    
    return_status = np.where(
        returned, # condition
        rng.choice(["approved", "rejected", "refunded"], row_count, p=[.55, .15, .30]), 
        "not_returned")
    
    # Refunded orders reverse recognized revenue; rejected returns retain it.

    revenue = np.where(return_status == "refunded", 0.0, discounted_price)
    profit = np.round(revenue - unit_cost, 2)
    dates = pd.to_datetime("2023-01-01") + pd.to_timedelta(
        rng.integers(0, 1096, row_count), unit="D"
    )

    df = pd.DataFrame({
        "Name": np.array(names, dtype=object)[customer_id],
        "Phone No.": np.array(phones, dtype=object)[customer_id],
        "Email": np.array(emails, dtype=object)[customer_id],
        "Product ID": np.array(product_ids, dtype=object)[product_id],
        "Customer ID": np.array([f"cust_{i:07d}" for i in range(customer_count)], dtype=object)[customer_id],
        "Profit per product ID": profit,    
        "Revenue per product ID": revenue,
        "Discount per product ID (%age)": discount_pct,
        "Amount - Product Pricing": base_price,
        "Discounted price": discounted_price,
        "Returns - total number of returns on that product id": returned.astype("int8"),
        "Return status approved, rejected, refunded": return_status,
        "Return ID": [f"ret_{i:08d}" if returned[i] else "" for i in range(row_count)],
        "Reason For returns": [rng.choice(["Damaged", "Wrong item", "Changed mind", "Not as described", ""])
                               if returned[i] else "" for i in range(row_count)],
        "City": np.array(cities, dtype=object)[customer_id],
        "State": np.array(states, dtype=object)[customer_id],
        "Country": "India",
        "Pincode": np.array(pincodes, dtype=object)[customer_id],
        "Product Name": np.array(product_names, dtype=object)[product_id],
        "Order Date": dates,
        "SKU ID": np.array(sku_ids, dtype=object)[product_id],
        "LTV": np.zeros(row_count),
        "Revenue per customer ID (Derived fields)": np.zeros(row_count),
        "Profit per customer ID (Derived fields)": np.zeros(row_count),
        "AOV": np.zeros(row_count),
        "Revenue": revenue,
        "Profit": profit,
    })

    # Customer-level aggregates are repeated on each order line for convenience.
    customer_group = df.groupby("Customer ID", sort=False) # cohort
    # groupby is a function of pandas
    customer_revenue = customer_group["Revenue"].transform("sum") # revenue per customer group, revenue by each cohort of users/customers
    customer_profit = customer_group["Profit"].transform("sum")
    # Each row represents one order in this synthetic dataset, so this is
    # average order revenue per customer (including refunded orders as $0).
    customer_aov = customer_group["Revenue"].transform("mean") # AOV per cohort
    
    df["LTV"] = customer_revenue.round(2)
    df["Revenue per customer ID (Derived fields)"] = customer_revenue.round(2)
    df["Profit per customer ID (Derived fields)"] = customer_profit.round(2)
    df["AOV"] = customer_aov.round(2)
    return df


if __name__ == "__main__":
    dataframe = generate_data()
    dataframe.to_csv(OUTPUT_PATH, index=False)
    print(f"Generated {len(dataframe):,} records: {OUTPUT_PATH}")
