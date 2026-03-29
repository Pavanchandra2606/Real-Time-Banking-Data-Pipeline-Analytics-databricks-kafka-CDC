import psycopg2
import random
from dotenv import load_dotenv
import io
import os
from faker import Faker
from tqdm import tqdm
from datetime import datetime, timedelta



load_dotenv() #loading the environment variables



db_config = {
    "host":"localhost",
    "port":5432,
    "database":"banking_database",
    "user":"postgres",
    "password": os.getenv("POSTGRES_PASSWORD")
    } # database configuration data

print("Connecting to the database...")

try:
    conn = psycopg2.connect(**db_config) #connecting to database
    cur = conn.cursor()
    print("connected to database")
except Exception as e:
    print(f" the following error occured while connecting to database:{e}")
#initial requirements
total_transactions = 5000000 #total number of transactions
batch_size = 50000 # batch size to insert into database

max_account_id = 300000   #total number of accounts
max_merchant_id = 50000   # total number of merchants

fake = Faker() # faker object


print("Generating 5M transactions...")
# generating the transaction details 
for batch_start in range(0, total_transactions, batch_size):

    buffer = io.StringIO() #inmemory file stream

    for _ in tqdm(range(batch_size), desc=f"Batch {batch_start//batch_size + 1}"):

        account_id = random.randint(1, max_account_id)
        merchant_id = random.randint(1, max_merchant_id)

        # Transaction type distribution
        transaction_type = "debit" if random.random() < 0.8 else "credit"

        # Amount distribution
        r = random.random()
        if r < 0.6:
            amount = round(random.uniform(5, 200), 2)
        elif r > 0.6 and r < 0.9:
            amount = round(random.uniform(200, 2000), 2)
        else:
            amount = round(random.uniform(2000, 20000), 2)

        # Status distribution
        s = random.random()
        if s < 0.95:
            status = "success"
        elif s> 0.95 and s < 0.99:
            status = "failed"
        else:
            status = "pending"

        # Random time last 3 years
        random_days = random.randint(0, 365 * 3)
        transaction_time = datetime.utcnow() - timedelta(days=random_days)

        buffer.write(
            f"{account_id},"
            f"{merchant_id},"
            f"{transaction_type},"
            f"{amount},"
            f"{transaction_time},"
            f"{status}\n"
        )

    buffer.seek(0)
# Inserting into database
    cur.copy_expert(
        """
        COPY banking.transactions
        (account_id, merchant_id, transaction_type, amount, transaction_time, transaction_status)
        FROM STDIN WITH CSV
        """,
        buffer
    )

    conn.commit()

    print(f"Inserted {batch_start + batch_size} transactions")

cur.close()
conn.close() # disconnecting the databse connection

print("5M transaction generation completed.")