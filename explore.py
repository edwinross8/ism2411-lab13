# Edwin Ross
# Lab 13
# 11 / 16 2026


import pandas as pd

# Exercise 1: Load the data
df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# Exercise 2: Filter by region

south = df[df['region'] == 'South']

print(len(south))
print(south.head())

