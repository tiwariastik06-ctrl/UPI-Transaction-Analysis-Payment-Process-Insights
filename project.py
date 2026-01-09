import pandas as pd
import random
from datetime import datetime, timedelta

# Number of records
n = 1000

# Sample values
banks = ['SBI', 'HDFC', 'ICICI', 'Axis', 'PNB']
statuses = ['Success', 'Failed']
failure_reasons = ['Network Issue', 'Insufficient Balance', 'Timeout', 'Bank Server Down', None]

data = []

start_date = datetime(2024, 1, 1)

for i in range(n):
    status = random.choice(statuses)
    
    data.append({
        'transaction_id': f'UPI{i+10001}',
        'transaction_date': start_date + timedelta(days=random.randint(0, 60)),
        'amount': random.randint(10, 50000),
        'status': status,
        'failure_reason': random.choice(failure_reasons) if status == 'Failed' else None,
        'bank_name': random.choice(banks),
        'payment_mode': 'UPI',
        'hour': random.randint(0, 23)
    })

df = pd.DataFrame(data)

# Save dataset
df.to_csv('upi_transactions.csv', index=False)

df.head()
