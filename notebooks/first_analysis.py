import pandas as pd
import matplotlib.pyplot as plt

# Create some sample data
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
    'Sales': [150, 200, 180, 240, 210]
}

# Load into pandas
df = pd.DataFrame(data)

# Print the data
print(df)

# Create a simple chart
df.plot(x='Month', y='Sales', kind='bar', title='Monthly Sales')
plt.tight_layout()
plt.savefig('outputs/sales_chart.png')
print("Chart saved!")
