import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create 12-month business dataset
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Revenue': [50000, 55000, 60000, 58000, 65000, 70000,
                68000, 75000, 80000, 85000, 90000, 100000],
    'Expenses': [30000, 32000, 35000, 34000, 38000, 40000,
                 39000, 42000, 45000, 47000, 50000, 55000],
    'Ad_Spend': [5000, 6000, 6500, 5500, 7000, 7500,
                 7200, 8000, 8500, 9000, 9500, 10000],
    'Profit': [20000, 23000, 25000, 24000, 27000, 30000,
               29000, 33000, 35000, 38000, 40000, 45000]
}

df = pd.DataFrame(data)

# 2. Category-wise sales
categories = ['Electronics', 'Clothing', 'Furniture',
              'Groceries', 'Beauty']
sales = [150000, 120000, 90000, 80000, 60000]

# 3. Generate order-value distribution
np.random.seed(42)
order_values = np.random.normal(2500, 700, 100)
order_values = np.clip(order_values, 500, 5000)

# 4. Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

fig.suptitle(
    'Executive Business Analytics Dashboard',
    fontsize=18, fontweight='bold', color='darkblue'
)

# Plot 1: Monthly Revenue vs Expenses
axes[0, 0].plot(
    df['Month'], df['Revenue'],
    marker='o', color='green', linewidth=2,
    label='Revenue'
)

axes[0, 0].plot(
    df['Month'], df['Expenses'],
    marker='s', color='red', linewidth=2,
    label='Expenses'
)

axes[0, 0].set_title('Monthly Revenue vs Expenses')
axes[0, 0].set_xlabel('Month')
axes[0, 0].set_ylabel('Amount (₹)')
axes[0, 0].legend()
axes[0, 0].grid(alpha=0.3)

# Plot 2: Advertising Spend vs Profit
axes[0, 1].scatter(
    df['Ad_Spend'], df['Profit'],
    color='purple', s=80, edgecolor='black',
    label='Monthly Profit'
)

axes[0, 1].set_title('Advertising Spend vs Profit')
axes[0, 1].set_xlabel('Advertising Spend (₹)')
axes[0, 1].set_ylabel('Profit (₹)')
axes[0, 1].legend()
axes[0, 1].grid(alpha=0.3)

# Plot 3: Category-wise Sales
bars = axes[1, 0].bar(
    categories, sales,
    color=['skyblue', 'orange', 'green',
           'pink', 'purple'],
    edgecolor='black',
    label='Category Sales'
)

axes[1, 0].set_title('Category-wise Sales')
axes[1, 0].set_xlabel('Product Category')
axes[1, 0].set_ylabel('Sales (₹)')
axes[1, 0].legend()

# Add value labels
axes[1, 0].bar_label(bars, padding=3)

# Plot 4: Order-value Histogram
axes[1, 1].hist(
    order_values, bins=10,
    color='coral', edgecolor='black',
    alpha=0.8, label='Order Values'
)

axes[1, 1].set_title('Order Value Distribution')
axes[1, 1].set_xlabel('Order Value (₹)')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].legend()
axes[1, 1].grid(axis='y', alpha=0.3)

# 5. Apply formatting and save dashboard
plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig('dashboard.png', dpi=300, bbox_inches='tight')

plt.show()

print("Dashboard successfully saved as dashboard.png")