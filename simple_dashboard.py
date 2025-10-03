"""
Task 8: Simple Sales Dashboard Design
=====================================

EXACT REQUIREMENTS:
1. Line Chart: Sales over Months
2. Bar Chart: Sales by Region  
3. Donut Chart: Sales by Category
4. Filter/Slicer for Region or Category
5. 3-4 insights written in text file
6. 1 screenshot or PDF export of dashboard
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load data
conn = sqlite3.connect('sales_data.db')
df = pd.read_sql_query("SELECT * FROM sales", conn)
df['sale_date'] = pd.to_datetime(df['sale_date'])
df['revenue'] = df['quantity'] * df['price']

# Add regions and categories
def assign_region(product):
    if product in ['Laptop', 'Monitor']: return 'West'
    elif product in ['Mouse', 'Keyboard']: return 'East'
    elif product in ['Headphones', 'Tablet']: return 'North'
    else: return 'South'

def assign_category(product):
    if product in ['Laptop', 'Monitor', 'Tablet']: return 'Electronics'
    elif product in ['Mouse', 'Keyboard']: return 'Accessories'
    elif product == 'Headphones': return 'Audio'
    else: return 'Other'

df['region'] = df['product'].apply(assign_region)
df['category'] = df['product'].apply(assign_category)
df['month_year'] = df['sale_date'].dt.to_period('M')

# 1. Line Chart: Sales over Months
plt.figure(figsize=(10, 6))
monthly_sales = df.groupby('month_year')['revenue'].sum()
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker='o', linewidth=2)
plt.title('Sales Revenue Over Time')
plt.xlabel('Month-Year')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('sales_over_months.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. Bar Chart: Sales by Region
plt.figure(figsize=(10, 6))
regional_sales = df.groupby('region')['revenue'].sum().sort_values(ascending=False)
bars = plt.bar(regional_sales.index, regional_sales.values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
plt.title('Sales Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height, f'${height:,.0f}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('sales_by_region.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. Donut Chart: Sales by Category
plt.figure(figsize=(10, 8))
category_sales = df.groupby('category')['revenue'].sum()
wedges, texts, autotexts = plt.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
centre_circle = plt.Circle((0,0), 0.70, fc='white')
plt.gca().add_artist(centre_circle)
plt.title('Sales Distribution by Category')
plt.axis('equal')
plt.tight_layout()
plt.savefig('sales_by_category.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. Comprehensive Dashboard
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Sales Dashboard', fontsize=16, fontweight='bold')

# Line chart
ax1.plot(monthly_sales.index.astype(str), monthly_sales.values, marker='o')
ax1.set_title('Sales Over Months')
ax1.set_xlabel('Month-Year')
ax1.set_ylabel('Revenue ($)')
ax1.tick_params(axis='x', rotation=45)

# Bar chart
ax2.bar(regional_sales.index, regional_sales.values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
ax2.set_title('Sales by Region')
ax2.set_xlabel('Region')
ax2.set_ylabel('Revenue ($)')

# Donut chart
wedges, texts, autotexts = ax3.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
centre_circle = plt.Circle((0,0), 0.70, fc='white')
ax3.add_artist(centre_circle)
ax3.set_title('Sales by Category')

# KPI summary
ax4.axis('off')
kpi_text = f"""
KEY METRICS:
Total Revenue: ${df['revenue'].sum():,.2f}
Total Units: {df['quantity'].sum()}
Avg Transaction: ${df['revenue'].mean():.2f}
Products: {df['product'].nunique()}
Regions: {df['region'].nunique()}
Categories: {df['category'].nunique()}
"""
ax4.text(0.1, 0.5, kpi_text, fontsize=12, verticalalignment='center')

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=300, bbox_inches='tight')
plt.show()

conn.close()
print("Dashboard created successfully!")
