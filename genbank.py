import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set a seed for reproducibility so the output is the same every time
np.random.seed(42)

# --- 1. Define Simulation Parameters ---
# These control the financial profile of the simulated user.
start_date = datetime(2025, 7, 1)
initial_balance = 10000

# Monthly income (salary) is consistent but has slight variation
salary_mean = 25000
salary_std_dev = 2000

# Fixed monthly expenses
rent_payment = 8000
loan_emi = 2500

# Variable income (e.g., freelance work)
freelance_income_mean = 2000
freelance_income_std_dev = 800

# Variable expenses (e.g., groceries, shopping)
other_debits_mean = 4000
other_debits_std_dev = 1000

# --- 2. Generate Transactions Month by Month ---
transactions_list = []
current_balance = initial_balance

# Loop through three months: July, August, September
for month_start in [start_date, datetime(2025, 8, 1), datetime(2025, 9, 1)]:

    # Add Salary Credit (occurs on the 1st of the month)
    salary_amount = max(0, int(np.random.normal(salary_mean, salary_std_dev)))
    current_balance += salary_amount
    transactions_list.append([month_start.strftime('%Y-%m-%d'), 'Credit', salary_amount, 'Salary', current_balance])

    # Add Rent Debit (occurs within the first week)
    rent_date = month_start + timedelta(days=np.random.randint(2, 7))
    current_balance -= rent_payment
    transactions_list.append([rent_date.strftime('%Y-%m-%d'), 'Debit', rent_payment, 'Rent', current_balance])

    # Add EMI Debit (occurs within the first week)
    emi_date = month_start + timedelta(days=np.random.randint(2, 8))
    current_balance -= loan_emi
    transactions_list.append([emi_date.strftime('%Y-%m-%d'), 'Debit', loan_emi, 'EMI', current_balance])

    # Add a couple of variable freelance credits at random times
    for _ in range(2):
        freelance_date = month_start + timedelta(days=np.random.randint(8, 28))
        freelance_amount = max(0, int(np.random.normal(freelance_income_mean, freelance_income_std_dev)))
        current_balance += freelance_amount
        transactions_list.append([freelance_date.strftime('%Y-%m-%d'), 'Credit', freelance_amount, 'Freelance', current_balance])

    # Add a few variable debits for other expenses
    for _ in range(3):
        debit_date = month_start + timedelta(days=np.random.randint(8, 28))
        other_debit_amount = max(0, int(np.random.normal(other_debits_mean, other_debits_std_dev)))
        current_balance -= other_debit_amount
        transactions_list.append([debit_date.strftime('%Y-%m-%d'), 'Debit', other_debit_amount, 'Other Spending', current_balance])

# --- 3. Create and Save the CSV File ---
# Convert the list of transactions into a pandas DataFrame
transactions_df = pd.DataFrame(transactions_list, columns=['Date', 'Transaction_Type', 'Amount', 'Description', 'Closing_Balance'])

# Sort the transactions by date to ensure chronological order
transactions_df = transactions_df.sort_values(by='Date').reset_index(drop=True)

# Save the DataFrame to a CSV file
transactions_df.to_csv('correlated_bank_statement.csv', index=False)

print("CSV file 'correlated_bank_statement.csv' has been generated.")
