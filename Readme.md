# 🚀 Real-Time Banking Data Pipeline & Analytics (Databricks + Kafka + CDC)

## 📌 Project Overview

This project demonstrates an **end-to-end real-time data engineering pipeline** built using modern data stack tools.
It captures change data from a transactional database, streams it through Kafka, processes it in Databricks using a **Medallion Architecture**, and delivers **analytics-ready datasets and dashboards**.

---

## 🧱 Architecture

PostgreSQL → Debezium (CDC) → Kafka → AWS S3 (Parquet) → Databricks (Bronze → Silver → Gold) → Dashboard

---

## ⚙️ Tech Stack

* **Database**: PostgreSQL (source)
* **CDC**: Debezium
* **Streaming**: Apache Kafka
* **Storage**: AWS S3 (Parquet format)
* **Processing**: Databricks (Delta Lake)
* **Data Modeling**: Star Schema (Dim & Fact tables)
* **Orchestration**: Databricks Jobs
* **Visualization**: Databricks Dashboard

---

## 🧩 Data Pipeline

### 🔹 Bronze Layer

* Raw CDC data ingested from Kafka
* Stored as Parquet files in S3
* No transformations applied

### 🔹 Silver Layer

* Cleaned and structured data
* Applied:

  * Deduplication
  * Schema enforcement
  * Incremental MERGE (CDC handling)

Tables:

* customers
* accounts
* transactions
* loans
* merchants

---

### 🔹 Gold Layer

#### ⭐ Core (Star Schema)

**Dimension Tables:**

* dim_customers (SCD Type 2)
* dim_accounts (SCD Type 2)
* dim_merchants
* dim_date

**Fact Tables:**

* fact_transactions
* fact_loans


![Star Schema](images/star_schema.png)

---

#### 📊 Serving Layer (Analytics Tables)

* analytics_daily_transactions_summary
* analytics_customers_summary
* analytics_merchant_category_summary
* analytics_customer_behavior

---

## 🔄 Data Modeling Approach

* Implemented **star schema** for analytical queries
* Used **surrogate keys** for dimension joins
* Applied **Slowly Changing Dimension (SCD Type 2)** for tracking history
* Built **incremental pipelines using MERGE** for idempotent processing

---

## ⚡ Key Features

* Real-time data ingestion using Kafka and Debezium
* Medallion architecture (Bronze → Silver → Gold)
* Incremental data processing with Delta Lake
* Historical tracking using SCD Type 2
* Optimized queries using partitioning and ZORDER
* Dashboard-ready serving layer tables

---

## 📊 Dashboard

Built a **live analytics dashboard in Databricks Dashboards** with:

* KPI metrics (customers, transactions, revenue, loans)
* Daily and quarterly spending trends
* Customer segmentation (High/Medium/Low value)
* Merchant category analysis

---

## 📈 Sample Insights

* Customer spending distribution across categories
* High-value customer identification
* Transaction trends over time
* Loan distribution by status

---

## 🧠 Key Learnings

* Designing scalable real-time data pipelines
* Handling CDC data with Debezium
* Implementing dimensional modeling (star schema)
* Building incremental data pipelines using MERGE
* Creating business-ready analytics layers

---


## 📸 Project Screenshots

### 🔹 Docker Containers

![Docker](images/docker_containers.png)


### 🔹 PostgreSQL Source Database

![Postgres UI](images/pgadmin_ui.png)

### 🔹 Kafka Streaming (Topics & Messages)

![Kafka UI topic](images/kafka_UI_topics.png)
![Kafka UI consumers](images/kafka_UI_consumers.png)


### 🔹 Databricks Dashboard

![Dashboard 1](images/databricks_dashboard1.png)
![Dashboard 2](images/databricks_dashboard2.png)
![Dashboard 3](images/databricks_dashboard3.png)




---

## 📂 Project Structure

```
project/
├── docker-compose.yaml


│
├── postgres_schema/
│   ├── index_creation.sql
│   ├── schema_creation.sql
│   ├── table_creation.sql


├── data_generation/
│   ├── customer_data_generation.py
│   ├── acccount_data_generation.py
│   ├── merchant_data_generation.py
│   ├── loans_data_generation.py
│   ├── transactions_data_generation.py

│
├── banking_databricks/
│   ├── SCHEMA_CREATION
│   ├── BRONZE_TABLES
│   ├── SILVER_TABLES
│   ├── GOLD_TABLE_LAYER


│
├── dashboard/
│   ├── dashboard_queries.sql
│
└── README.md
```

---

## 🙌 Conclusion

This project showcases a **production-style data engineering workflow**, combining real-time streaming, scalable data processing, and analytics-ready modeling to support business insights.

---

