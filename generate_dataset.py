"""
Generate a realistic EV Buyer Dataset with 10,000 records.
Matches the assignment description exactly.
"""
import pandas as pd
import numpy as np

np.random.seed(42)
n = 10000

# Demographics
age = np.random.randint(18, 70, size=n)
gender = np.random.choice(['Male', 'Female', 'Other'], size=n, p=[0.48, 0.48, 0.04])
income = np.random.normal(60000, 20000, size=n).clip(15000, 200000).round(0)
city_type = np.random.choice(['Urban', 'Suburban', 'Rural'], size=n, p=[0.45, 0.35, 0.20])

# Driving Habits
daily_commute_distance = np.random.exponential(25, size=n).clip(1, 150).round(1)
current_car_type = np.random.choice(['Gasoline', 'Diesel', 'Hybrid', 'Electric', 'None'], 
                                      size=n, p=[0.40, 0.20, 0.15, 0.05, 0.20])

# Charging Infrastructure
home_charging_prob = np.where(city_type == 'Urban', 0.6, 
                     np.where(city_type == 'Suburban', 0.5, 0.3))
home_charger = np.array([np.random.choice(['Yes', 'No'], p=[p, 1-p]) for p in home_charging_prob])

work_charging_prob = np.where(city_type == 'Urban', 0.5, 
                     np.where(city_type == 'Suburban', 0.35, 0.2))
workplace_charger = np.array([np.random.choice(['Yes', 'No'], p=[p, 1-p]) for p in work_charging_prob])

# Psychological Factors
environmental_concern = np.random.choice(['Low', 'Medium', 'High'], size=n, p=[0.25, 0.40, 0.35])

# Range Anxiety Level (influenced by commute distance, charger availability, current car type)
range_anxiety_scores = np.zeros(n)
range_anxiety_scores += np.where(daily_commute_distance > 50, 2, 
                        np.where(daily_commute_distance > 25, 1, 0))
range_anxiety_scores += np.where(home_charger == 'No', 1.5, 0)
range_anxiety_scores += np.where(workplace_charger == 'No', 1, 0)
range_anxiety_scores += np.where(current_car_type == 'Electric', -1, 
                        np.where(current_car_type == 'Hybrid', -0.5, 0.5))
range_anxiety_scores += np.random.normal(0, 1, size=n)

range_anxiety_level = np.where(range_anxiety_scores < 1.5, 'Low',
                      np.where(range_anxiety_scores < 3.5, 'Medium', 'High'))

# Will Buy EV (influenced by income, environmental concern, charger availability, age, commute)
buy_score = np.zeros(n, dtype=float)
buy_score += (income - 50000) / 30000  # Higher income -> more likely
buy_score += np.where(environmental_concern == 'High', 1.5, 
             np.where(environmental_concern == 'Medium', 0.5, -0.5))
buy_score += np.where(home_charger == 'Yes', 1, -0.5)
buy_score += np.where(workplace_charger == 'Yes', 0.5, 0)
buy_score += np.where(daily_commute_distance < 50, 0.5, -0.5)
buy_score += np.where(city_type == 'Urban', 0.5, 
             np.where(city_type == 'Suburban', 0, -0.5))
buy_score += np.where(range_anxiety_level == 'Low', 0.5, 
             np.where(range_anxiety_level == 'Medium', 0, -1))
buy_score += np.random.normal(0, 1.5, size=n)

buy_prob = 1 / (1 + np.exp(-buy_score))
will_buy_ev = np.where(buy_prob > 0.5, 'Yes', 'No')

# Create DataFrame
df = pd.DataFrame({
    'Age': age,
    'Gender': gender,
    'Income': income,
    'City_Type': city_type,
    'Daily_Commute_Distance': daily_commute_distance,
    'Current_Car_Type': current_car_type,
    'Home_Charger': home_charger,
    'Workplace_Charger': workplace_charger,
    'Environmental_Concern': environmental_concern,
    'Range_Anxiety_Level': range_anxiety_level,
    'Will_Buy_EV': will_buy_ev
})

# Introduce ~2% missing values in Income and Daily_Commute_Distance
income_mask = np.random.random(n) < 0.02
commute_mask = np.random.random(n) < 0.02
df.loc[income_mask, 'Income'] = np.nan
df.loc[commute_mask, 'Daily_Commute_Distance'] = np.nan

print(f"Dataset shape: {df.shape}")
print(f"Missing Income: {df['Income'].isna().sum()}")
print(f"Missing Commute: {df['Daily_Commute_Distance'].isna().sum()}")
print(f"Will_Buy_EV distribution:\n{df['Will_Buy_EV'].value_counts()}")
print(f"Range_Anxiety_Level distribution:\n{df['Range_Anxiety_Level'].value_counts()}")

df.to_csv('c:/Users/durga prasad neupane/OneDrive/Desktop/improvement/ev_buyer_dataset.csv', index=False)
print("\nDataset saved to ev_buyer_dataset.csv")
