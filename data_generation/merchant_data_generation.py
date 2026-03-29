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
    conn = psycopg2.connect(**db_config) #connecting to the database
    cur = conn.cursor()
except Exception as e:
    print(f" the following error occured while connecting to database:{e}")


# initial requirements
total_merchants = 50000 #total number of merchants
batch_size = 10000 # batch size to insert into database

merchant_categories = [
    "grocery", "electronics", "restaurant", "fuel",
    "travel", "fashion", "healthcare",
    "entertainment", "online", "utilities"
] # type oof merchant category 

fake = Faker() # creating a faker object


print("generating merchant data....")

# Generating the data

for batch_start in range(0, total_merchants, batch_size):

    buffer = io.StringIO()

    for _ in tqdm(range(batch_size), desc=f"Batch {batch_start // batch_size + 1}"):

        merchant_name = fake.company().replace(",", "")
        category = random.choice(merchant_categories)
        city = fake.city().replace(",", "")

        buffer.write(
            f"{merchant_name},"
            f"{category},"
            f"{city}\n"
        )

    buffer.seek(0)
# Inserting into database
    cur.copy_expert(
        """
        COPY banking.merchants
        (merchant_name, category, city)
        FROM STDIN WITH CSV
        """,
        buffer
    )

    conn.commit()

    print(f"Inserted {batch_start + batch_size} merchants")

cur.close()
conn.close() # disconnecting the connection

print("Merchant generation completed.")

