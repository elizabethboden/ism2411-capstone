"""
ISM2411 Capstone — Accounting Analysis
Author: Elizabeth Boden
Date:  12/6/26 

Business Questions:
  1. [Your question 1]
  2. [Your question 2]
  3. [Your question 3]

AI Disclosure: [What, if anything, you used AI for]
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_accounting.csv"   
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

# Data Quality Issues: 
# 1. Invoice Date has 29 missing values.
# 2. Department has 103 missing values.
# 3. Days To Pay has 96 missing values. 
# 4. Amount is stored as text instead of a numeric value.
# 5. Days To Pay has an unusually high maximum values of 9999. 



