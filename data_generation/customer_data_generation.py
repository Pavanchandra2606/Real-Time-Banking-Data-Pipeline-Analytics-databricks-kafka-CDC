import psycopg2
import random
from dotenv import load_dotenv
import io
import os
from faker import Faker
from tqdm import tqdm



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
    conn = psycopg2.connect(**db_config) # connecting to postgres database 
    cur = conn.cursor()
except Exception as e:
    print(f" the following error occured while connecting to database:{e}")

total_customers = 200000 #200k customers
batch_size = 25000   #25k batch size(each time number of customers are insted to the database)

mail_domains = ["mail.com", "hotspot.com", "yahoo.com"] # sample mail id domains


fake = Faker() # creating a faker object 

"""
we are storing the data in memory (rather than creating a file) then inserting it into database
"""

### generating customer data to insert into postgres database ###

for batch_start in range(0, total_customers, batch_size):
    buffer = io.StringIO()

    for i in tqdm(range(batch_size), desc = f"batch {batch_start//batch_size+1}"):

        global_index = batch_start + i

        first_name = fake.first_name().lower()
        middle_name = fake.first_name().lower() if random.random() < 0.5 else "" # randomly making middle name value as Null
        last_name =fake.last_name().lower()

        random_number = random.randint(1,999)
        mail_domain = random.choice(mail_domains)

        if middle_name:
            name_chance = random.choice([f"{middle_name}",f"{last_name}"])
            email = f"{first_name}.{name_chance}.{random_number}{global_index}@{mail_domain}"
        else:
            email = f"{first_name}.{last_name}.{random_number}{global_index}@{mail_domain}"
        buffer.write(
            f"{first_name},"
            f"{middle_name},"
            f"{last_name},"
            f"{email}\n"
        )
    buffer.seek(0)
# Inserting customer data into postgres database
    cur.copy_expert(
        """
        COPY banking.customers
        (first_name, middle_name, last_name, email)
        FROM STDIN WITH CSV
        """,
        buffer
        )

    conn.commit()
    print(f"Inserted {batch_start + batch_size} customers")

cur.close()
conn.close() # closing the connection to the database

print("Finished inserting customers successfully")