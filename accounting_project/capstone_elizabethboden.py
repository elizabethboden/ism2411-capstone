"""
ISM2411 Capstone — Accounts Payable Ledger Analysis
Author: Elizabeth Boden
Date:  12/6/26 

Business Questions:
  1. Which expense categories have the most late payments?
  2. Which vendors recieve the largest share of company spending?
  3. Which quarters have the highest and lowest company spending?
  4. Which vendors get paid late most often?

AI Disclosure: AI USE: Explainer (asked about how to save a chart as a PNG file)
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
# 5. Days To Pay has an unusually high maximum value of 9999. 

# ── 2. CLEAN ──────────────────────────────────────────────────

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Drop rows missing essential identifiers
# Reason: an invoice date is needed to track when the expense occurred
df = df.dropna(subset=["invoice_date"])

# Parse invoice_date — coerce bad dates to NaT
df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")

# Fix amount: strip "$" and ",", convert to float
df["amount"] = df["amount"].str.replace("$", "", regex=False)
df["amount"] = df["amount"].str.replace(",", "", regex=False).astype(float)
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Keep negative amounts
# Reason: negative amounts represent credit memos from vendors and are valid accounting records

# Remove impossible Days To Pay values
# Reason: 9999 days to pay is an unrealistic payment time 
df = df[df["days_to_pay"] != 9999]

# Fill missing Days To Pay with median 
# Reason: the median is less affected by unusually high payment times
df["days_to_pay"] = df["days_to_pay"].fillna(df["days_to_pay"].median())

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
df["expense_category"] = df["expense_category"].str.strip().str.title()
print(df["expense_category"].value_counts()) # spot the misspellings
df["expense_category"] = df["expense_category"].replace(
    {"Office Suplies": "Office Supplies", "Sofware": "Software"}
)

# Remove duplicates
df = df.drop_duplicates()
print("Clean shape:", df.shape)

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["payment_difference"] = df["days_to_pay"] - df["payment_terms"].str.replace("Net ", "", regex=False).astype(int)
df["month"] = df["invoice_date"].dt.month
df["quarter"] = df["invoice_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())
print("\nAmount by department:")
print(df.groupby("department")["amount"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which expense categories have the most late payments?

df["paid_late"] = df["payment_difference"] > 0

late_by_category = df.groupby("expense_category")["paid_late"].sum()
late_by_category = late_by_category.sort_values(ascending=False)

print("\nLate payments by expense category:")
print(late_by_category)

late_by_category.plot(kind="bar")
plt.title("Late Payments by Expense Category")
plt.xlabel("Expense Category")
plt.ylabel("Number of Late Payments")
plt.tight_layout()
plt.savefig("charts/late_payments_by_category.png", dpi=150, bbox_inches="tight")
plt.show()

# Travel had the most late payments with 411, while Consulting had the fewest with 121.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Which vendors receive the largest share of company spending? 

vendor_spending = df.groupby("vendor")["amount"].sum().sort_values(ascending=False)
vendor_spending = vendor_spending.sort_values(ascending=False)

print("\nSpending by vendor:")
print(vendor_spending)

vendor_spending.plot(kind="bar")
plt.title("Total Spending by Vendor")
plt.xlabel("Vendor")
plt.ylabel("Total Amount ($)")
plt.tight_layout()
plt.savefig("charts/total_spending_by_vendor.png", dpi=150, bbox_inches="tight")
plt.show()

# Ledgerly Cloud had the highest total spending at $3,338,853.96, while Keystone Print Shop had the lowest at $75,942.65.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which quarters have the highest and lowest company spending?

quarterly_spending = df.groupby("quarter")["amount"].sum()

print("\nTotal spending by quarter:")
print(quarterly_spending)

quarterly_spending.plot(kind="bar")
plt.title("Total Spending by Quarter")
plt.xlabel("Quarter")
plt.ylabel("Total Amount ($)")
plt.tight_layout()
plt.savefig("charts/quarterly_spending.png", dpi=150, bbox_inches="tight")
plt.show()

# Spending was highest in Quarter 1 at $5,928,711.32 and lowest in Quarter 3 at $4,109,625.22

# ── 8. BUSINESS QUESTION 4 ────────────────────────────────────
# Which vendors get paid late most often?

late_by_vendor = df.groupby("vendor")["paid_late"].sum()
late_by_vendor = late_by_vendor.sort_values(ascending=False)

print("\nLate payments by vendor:")
print(late_by_vendor)

late_by_vendor.plot(kind="bar")
plt.title("Late Payments by Vendor")
plt.xlabel("Vendor")
plt.ylabel("Number of Late Payments")
plt.tight_layout()
plt.savefig("charts/late_payments_by_vendor.png", dpi=150, bbox_inches="tight")
plt.show()  

# Suncoast Travel Group had the most late payments with 300, while Meridian Advisory had the fewest with 54.

# ── 9. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")

