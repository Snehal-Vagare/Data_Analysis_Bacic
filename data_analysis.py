#Import requird libraries
import pandas as pd
import matplotlib.pyplot as plt


# Load your CSV file


df = pd.read_csv(
    r'C:\Users\Snehal Vagare\OneDrive\Desktop\skillbit Project 1\Skillbit Project 2\skillbit project 4\skillbit project 5\sales_data.csv',
    encoding='latin1'   # or 'ISO-8859-1'
)

print(df.head())
print("\n-----------------------------------------------------------\n")


# View first 5 rows
print(df.head())
print("\n-----------------------------------------------------------\n")

print(df.info())      # Data types & null values
print("\n-----------------------------------------------------------\n")

print(df.describe())  # Statistical summary
print("\n-----------------------------------------------------------\n")

print(df.columns)

print("\n-----------------------------------------------------------\n")
sales_by_product = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)


# Plot
plt.figure(figsize=(10,6))
sales_by_product.plot(kind='bar')
plt.title('Top 10 Products by Total Sales')
plt.xlabel('Product Name')
plt.ylabel('Sales')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()