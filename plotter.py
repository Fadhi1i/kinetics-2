import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# 1. Load the data
data = pd.read_excel('large_kinetics_data.xlsx')

# --- THE DATA CLEANING FIX ---
# Only keep data points where Concentration is greater than 5.0
data = data[data['Concentration'] > 5.0]

# 2. Calculate ALL the columns
data['ln(C)'] = np.log(data['Concentration'])         # First-order
data['1/C'] = 1 / data['Concentration']               # Second-order
data['1/C^2'] = 1 / (data['Concentration'] ** 2)      # Third-order

# 3. Create the Visuals (A 2x2 grid)
fig, axs = plt.subplots(2, 2, figsize=(12, 10))

# Zero Order
axs[0, 0].plot(data['Time'], data['Concentration'], 'bo', markersize=1, alpha=0.2)
axs[0, 0].set_title('Zero Order: [A] vs Time')
axs[0, 0].set_ylabel('Concentration')

# First Order
axs[0, 1].plot(data['Time'], data['ln(C)'], 'go', markersize=1, alpha=0.2)
axs[0, 1].set_title('First Order: ln[A] vs Time')
axs[0, 1].set_ylabel('ln(C)')

# Second Order
axs[1, 0].plot(data['Time'], data['1/C'], 'ro', markersize=1, alpha=0.2)
axs[1, 0].set_title('Second Order: 1/[A] vs Time')
axs[1, 0].set_ylabel('1/C')

# Third Order
axs[1, 1].plot(data['Time'], data['1/C^2'], 'mo', markersize=1, alpha=0.2)
axs[1, 1].set_title('Third Order: 1/[A]^2 vs Time')
axs[1, 1].set_ylabel('1/C^2')

plt.tight_layout()
plt.show()

# 4. The Math: The R-Squared Scoreboard & Automated Verdict
orders = {
    'Zero': data['Concentration'],
    'First': data['ln(C)'],
    'Second': data['1/C'],
    'Third': data['1/C^2']
}

print("\n--- Automated Reaction Order Analysis ---")

# Variables to track the "winning" order
best_order = ""
highest_r_squared = 0
best_k = 0

# Loop through all 4 orders to find the best fit
for order_name, y_values in orders.items():
    slope, intercept, r_value, p_value, std_err = linregress(data['Time'], y_values)
    r_squared = r_value ** 2
    
    # Print the scoreboard
    print(f"{order_name} Order R-squared: {r_squared:.4f}")
    
    # The 'If' statement: Is this the new high score?
    if r_squared > highest_r_squared:
        highest_r_squared = r_squared
        best_order = order_name
        
        # Calculate the correct 'k' based on the winning order
        if order_name in ['Zero', 'First']:
            best_k = -slope
        elif order_name == 'Second':
            best_k = slope
        elif order_name == 'Third':
            best_k = slope / 2

# Print the final, automated verdict
print("\n🏆 --- FINAL VERDICT --- 🏆")
print(f"The reaction is definitively {best_order} Order!")
print(f"Winning Fit (R-squared): {highest_r_squared:.4f}")
print(f"Calculated Rate Constant (k): {best_k:.4f}")