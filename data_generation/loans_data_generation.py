import psycopg2
import random
from dotenv import load_dotenv
import io
import os
from faker import Faker
from tqdm import tqdm
from datetime import date, timedelta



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
    conn = psycopg2.connect(**db_config) # connecting to database
    cur = conn.cursor()
    print("connected to database")
except Exception as e:
    print(f" the following error occured while connecting to database:{e}")

# initializing requriements 
total_customers = 200000 #number of customers
loan_ratio = 0.35 #percentage of customers has loans
batch_size = 10000 #batch size to insert into database

fake = Faker() #creating a faker object

print("Generating loans...")

eligible_customers = random.sample(
    range(1, total_customers + 1),
    int(total_customers * loan_ratio)
) # randomly selecting the customers for loans

buffer = io.StringIO() #inmemory file stream
batch_counter = 0
# generating the loan details  
for customer_id in tqdm(eligible_customers):

    # Loan amount distribution
    r = random.random()

    if r < 0.5:
        loan_amount = round(random.uniform(5000, 50000), 2)
        interest_rate = round(random.uniform(10, 18), 2)
    elif r > 0.5 and r < 0.85:
        loan_amount = round(random.uniform(50000, 300000), 2)
        interest_rate = round(random.uniform(7, 12), 2)
    else:
        loan_amount = round(random.uniform(300000, 1000000), 2)
        interest_rate = round(random.uniform(4, 8), 2)

    # Loan status distribution
    s = random.random()
    if s < 0.8:
        status = "active"
    elif s > 0.8 and s < 0.9:
        status = "closed"
    elif s > 0.9 and s < 0.95:
        status = "defaulted"
    else:
        status = "rejected"

    issued_date = date.today() - timedelta(days=random.randint(30, 365 * 5))
    loan_term = random.choice([12, 24, 36, 60, 120])

    buffer.write(
        f"{customer_id},"
        f"{loan_amount},"
        f"{status},"
        f"{interest_rate},"
        f"{issued_date}\n"
    )

    batch_counter += 1
# Inserting into database
    if batch_counter % batch_size == 0:
        buffer.seek(0)

        cur.copy_expert(
            """
            COPY banking.loans
            (customer_id, loan_amount, loan_status, interest_rate, issued_date)
            FROM STDIN WITH CSV
            """,
            buffer
        )

        conn.commit()
        buffer = io.StringIO()

# Final flush
buffer.seek(0)
cur.copy_expert(
    """
    COPY banking.loans
    (customer_id, loan_amount, loan_status, interest_rate, issued_date)
    FROM STDIN WITH CSV
    """,
    buffer
)
conn.commit()

cur.close()
conn.close() #closing the connection to the database

print("Loan generation completed.")
