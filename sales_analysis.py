import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

print("Total Sales:", df['SALES'].sum())
print("Average Sales:", df['SALES'].mean())
print("Maximum Sales:", df['SALES'].max())
print("Minimum Sales:", df['SALES'].min())

product_sales = df.groupby('PRODUCTLINE')['SALES'].sum().sort_values(ascending=False)
print(product_sales)

product_sales.plot(kind='bar')
plt.title("Sales by Product Line")
plt.show()
country_sales = df.groupby('COUNTRY')['SALES'].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Countries:")
print(country_sales)

country_sales.plot(kind='bar')
plt.title("Top 5 Countries by Sales")
plt.xlabel("Country")
plt.ylabel("Sales")
plt.show()