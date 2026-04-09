import numpy as np
import pandas as pd
np.random.seed(42)
m = 1000
# Feature: square footage
sqft = np.random.uniform(500, 4000, m)
# Noise in price
noise = np.random.normal(0, 30, m)  # ±$30k
# Price in $1000s
price = 50 + 0.2 * sqft + noise  # linear relation
# Ensure price is positive
price = np.clip(price, 50, None)
# Create DataFrame
df = pd.DataFrame({
    "SquareFootage": sqft,
    "PriceK": price
})
# Save CSV
df.to_csv("HouseSize_vs_Price.csv", index=False)