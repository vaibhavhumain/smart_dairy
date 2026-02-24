import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("Dairy_dataset.xlsx",header=2)

df.columns = df.columns.str.strip()

df['Date'] = pd.to_datetime(df['Date'])

df.rename(columns={
    'Quantity Sold (Units)': 'Quantity',
    'Price (INR)': 'Price',
    'Temperature (°C)': 'Temperature'
}, inplace=True)

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())

df_monthly = df.groupby(
    [pd.Grouper(key='Date', freq='ME'), 'Product Name', 'Region']
)['Quantity'].sum().reset_index()

print(df_monthly)

# df_total = df_monthly.groupby('Date')['Quantity'].sum().reset_index()

# plt.figure(figsize=(12,6))
# sns.lineplot(data=df_total, x='Date', y='Quantity')
# plt.title("Overall Monthly Dairy Demand")
# plt.xticks(rotation=45)
# plt.show()
