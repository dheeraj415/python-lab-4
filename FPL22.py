import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []
for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=['Label', 'Sales'])
positions = list(range(n))

# Line chart: use record positions to preserve order and repeated labels.
plt.figure(figsize=(10, 5))
plt.plot(positions, df['Sales'], marker='o')
plt.xticks(positions, df['Label'], rotation=45, ha='right')
plt.title('Sales Line Chart')
plt.xlabel('Label')
plt.ylabel('Sales')
plt.tight_layout()
plt.savefig('sales_line.png', dpi=150)
plt.close()

# Bar chart: each record gets its own bar, even for repeated labels.
plt.figure(figsize=(10, 5))
sns.barplot(x=positions, y=df['Sales'], order=positions, color='C0')
plt.xticks(positions, df['Label'], rotation=45, ha='right')
plt.title('Sales Bar Chart')
plt.xlabel('Label')
plt.ylabel('Sales')
plt.tight_layout()
plt.savefig('sales_bar.png', dpi=150)
plt.close()

# idxmax returns the first maximum in input order.
highest = df.loc[df['Sales'].idxmax()]
print(f"Total Sales: {df['Sales'].sum():.2f}")
print(f"Highest Sales Label: {highest['Label']}")
print(f"Highest Sales: {highest['Sales']:.2f}")
