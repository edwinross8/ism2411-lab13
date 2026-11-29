# Edwin Ross
# Lab 13
# 11 / 16 / 2026


# Self-Assessment

# 1- Boolean filters check each row against a condition and
# only keep the rows where the condition is true

# 2- df["revenue"] returns a Series, while df[["revenue"]]
# returns a DataFrame. This matters when code needs a DataFrame
# instead of a single column

# 3- Pandas makes it easy to look through large amounts of data
# quickly and perform repetitive operations without having to
# manually do everything in Excel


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


# Exercise 3: Top 5 by revenue

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)



# Exercise 4: Two-condition filter

big_south = df[(df['region']=='South') & (df['revenue']>1000)]

print(len(big_south))
print(big_south.head())


# Exercise 5: Calculate revenue per unit
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6: Explore regions
print(df['region'].unique())
print(df['region'].value_counts())



# Exercise 7: Select columns

sales_subset = df[['region', 'product', 'revenue']]

print(sales_subset.shape)


# Exercise 8: Save the explored data

df.to_csv('data/explored.csv', index=False)

print("File saved successfully.")