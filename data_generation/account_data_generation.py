import psycopg2
import random
from dotenv import load_dotenv
import os
import io
from faker import Faker
from tqdm import tqdm

load_dotenv() #loading the environement variables 

db_config = {
    "host":"localhost",
    "port":5432,
    "database":"banking_database",
    "user":"postgres",
    "password": os.getenv("POSTGRES_PASSWORD")
    } # database configuration data





print("Connecting to the database...")

try:
    conn = psycopg2.connect(**db_config) #connecting to postgres database
    cur = conn.cursor()
    print("connected to database")
except Exception as e:
    print(f" the following error occured while connecting to database:{e}")

print("starting the account generation")
total_customers = 200000 # 200k customers

batch_size = 25000 #25k batch size 

account_types = ["saving", "current", "salary", "joint"] # type of accounts in a banking system

statuses = ["active","inactive","closed"] #types of account status in a banking system 

fake = Faker() # creating a faker object

customer_ids = list(range(1,total_customers+1)) # list of customer id in the sequence 
"""
we are storing the data in memory (rather than creating a file) then inserting it into database
"""
batch_counter = 0
buffer = io.StringIO() #creating a inmemory file stream 
# generating a account data and storing it in memory 
for customer_id in tqdm(customer_ids):
    ran = random.random()
    if ran < 0.6:
        num_accounts = random.choice([1,2])
    elif ran > 0.6 and ran < 0.9:
        num_accounts = random.choice([1,2,3])
    else:
        num_accounts = random.choice([2,3,4])
    
    for i in range(num_accounts):
        
        account_type = random.choice(account_types)
        balance = round(random.uniform(100,100000),2)
        status = random.choice(statuses)
        open_at = fake.date_time_between(start_date="-5y", end_date="now")


        buffer.write(
            f"{customer_id},"
            f"{account_type},"
            f"{balance},"
            f"{status},"
            f"{open_at}\n"
        )

        batch_counter += 1
        # Inserting accounts data into postgres database
        if batch_counter % batch_size == 0:

            buffer.seek(0)

            cur.copy_expert(
                """
                COPY banking.accounts
                (customer_id, account_type, balance, account_status, open_at)
                FROM STDIN WITH CSV
                """,
                buffer
            )

            conn.commit()
print("final batch inserting...")

buffer.seek(0)
cur.copy_expert(
    """
    COPY banking.accounts
    (customer_id, account_type, balance, account_status, open_at)
    FROM STDIN WITH CSV
    """,
    buffer
    )

conn.commit()

cur.close()
conn.close() #disconnecting from database

print("Account generation is successfully")