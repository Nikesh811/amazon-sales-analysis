import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Amazon.csv")

df["ProductName"] = df["ProductName"].str.strip().str.lower()
df["Category"] = df["Category"].str.strip().str.lower()


def product_to_category(words, category):
  pattern = "|".join(words)
  df.loc[df["ProductName"].str.contains(pattern, case=False, na=False),"Category"] = category

electronic_keyword = ["camera","laptop","drone","microphone","power bank","webcam","projector","tablet","mobile","phone","charger","smartphone","smartwatch","monitor","headphone","earphone","tv","speaker","mouse","keyboard","smart light bulb","led","memory card","portable ssd","ssd","router","hdmi cable","external hdd","earbuds"]
cloth_keyword = ["dress","t-shirt","jeans","shirt","backpack","jacket"]
book_keyword = ["books","book","novel","children's book"]
games_keyword = ["kid toy","toy","puzzle","game","board game"]
home_keyword = ["chair","desk organizer","bottle","air fryer","cookware set","desk plant","vacuum cleaner","cleaner","pot","kettle"]
sports_keywords = ["fitness","sunglasses","yoga mat","shoes"]
product_to_category(electronic_keyword,"electronics")
product_to_category(cloth_keyword,"clothing")
product_to_category(book_keyword,"books")
product_to_category(games_keyword,"toys & games")
product_to_category(home_keyword,"home & kitchen")
product_to_category(sports_keywords,"sports & outdoors")

print(df["ProductName"].unique())
print(df["Category"].unique())
print(df.groupby("ProductName")["Category"].unique())
print(df.groupby("ProductName")["Category"].nunique())
print(df.groupby("ProductName")["Category"].nunique().value_counts())
print(df["Category"].value_counts())
print(df.columns)
print(df.isnull().sum())
print(df.describe())

print(df.columns)
print(df["OrderDate"])
df["OrderDate"] = pd.to_datetime(df["OrderDate"])
print(df["OrderDate"])

print(df["Category"].value_counts())
#Product Distribution by Category
df["Category"].value_counts().plot(kind="bar", figsize=(8,5))
plt.title("Product Distribution by Category")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()

#Total Sales by Category
print(df.groupby("Category")["TotalAmount"].sum().sort_values(ascending=False))
df.groupby("Category")["TotalAmount"].sum().sort_values(ascending=False).plot(kind="bar", figsize=(10,5))
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.show()
#Top Selling Products
print(df.groupby("ProductName")["Quantity"].sum().sort_values(ascending=False))
top_product = df.groupby("ProductName")["Quantity"].sum().sort_values(ascending=False).head(10)
sns.barplot(x=top_product.index, y=top_product.values)
plt.title("Top Selling Products")
plt.show()

#Payment Method Distribution
print(df["PaymentMethod"].value_counts())
df["PaymentMethod"].value_counts().plot(kind="pie", autopct ="%1.1f%%")
plt.title("Payment Method Distribution")
plt.show()

#Country wise Sales
print(df.groupby("Country")["TotalAmount"].sum().sort_values(ascending=False))
country_sales = df.groupby("Country")["TotalAmount"].sum().sort_values(ascending=False)
plotting = country_sales.plot(kind="bar", figsize=(10,6))
plt.title("Country wise Sales")
plt.xlabel("Country")
plt.ylabel("Sales Number")
for i, value in enumerate(country_sales):
  plotting.text(i, value , f"{value:.0f}", ha='center', va = 'bottom')
plt.show()

df["Category"] = df["Category"].str.title()
print(df["Category"].unique())
df.to_csv("cleaned_amazon.csv", index=False)