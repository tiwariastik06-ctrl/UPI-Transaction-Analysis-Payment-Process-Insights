import pandas as pd

# Load dataset
df = pd.read_csv("upi_transactions.csv")

# Basic info
print(df.head())
print(df.info())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Success vs Failure count
print("\nTransaction Status Count:")
print(df['status'].value_counts())

# Failure reasons
print("\nFailure Reasons:")
print(df['failure_reason'].value_counts())

import pandas as pd

df = pd.read_csv("upi_transactions.csv")

# pehle ka analysis code...

# 👇 YAHAN STEP 4 ka code paste karo
# DATA CLEANING
df['transaction_date'] = pd.to_datetime(df['transaction_date'])
...

# ----- STEP 5: DERIVED COLUMNS -----

# Month column from transaction_date
df['month'] = df['transaction_date'].dt.month_name()

# Failed flag (1 = Failed, 0 = Success)
df['is_failed'] = df['status'].apply(lambda x: 1 if x == 'Failed' else 0)

# Verify
print(df[['transaction_date', 'month', 'status', 'is_failed']].head())

# Month-wise failed transactions
monthly_failures = df.groupby('month')['is_failed'].sum()
print("\nMonthly Failed Transactions:")
print(monthly_failures)

# Bank-wise failure percentage
bank_failure_pct = df.groupby('bank_name')['is_failed'].mean() * 100
print("\nBank-wise Failure Percentage:")
print(bank_failure_pct)

# STEP 7: Save cleaned dataset
df.to_csv("upi_transactions_cleaned.csv", index=False)
print("Cleaned dataset saved successfully")

import matplotlib.pyplot as plt

df['status'].value_counts().plot(kind='bar')
plt.title("Transaction Status Distribution")
plt.xlabel("Status")
plt.ylabel("Count")
plt.show()

monthly_failures.plot(kind='bar')
plt.title("Monthly Failed Transactions")
plt.xlabel("Month")
plt.ylabel("Failed Count")
plt.show()

bank_failure_pct.plot(kind='bar')
plt.title("Bank-wise Failure Percentage")
plt.ylabel("Failure %")
plt.show()
