/* seting the query to run in banking schema */
SET search_path TO banking;

/* customers table */
CREATE TABLE IF NOT EXISTS customers (
    customer_id BIGSERIAL PRIMARY KEY, -- customer unique number or identifier 
    first_name VARCHAR(100) NOT NULL,
    middle_name VARCHAR(100), -- can be null
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

/* accounts table */
CREATE TABLE IF NOT EXISTS accounts (
    account_id BIGSERIAL PRIMARY KEY, -- accounts unique number or identifier
    customer_id BIGINT NOT NULL, -- customer unique number (foreign key)
    account_type VARCHAR(50) NOT NULL,
    balance NUMERIC(18,2) NOT NULL, -- positive number 
    account_status VARCHAR(50) NOT NULL,
    open_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_accounts_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),
    CONSTRAINT chk_balance_non_negative
        CHECK (balance >= 0)
);

/* merchants table */
CREATE TABLE IF NOT EXISTS merchants (
    merchant_id BIGSERIAL PRIMARY KEY, -- merchants unique number or identifier 
    merchant_name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL
);

/* transactions table */
CREATE TABLE IF NOT EXISTS transactions (
    transactions_id BIGSERIAL PRIMARY KEY, -- each transactions unique number or identifier
    account_id BIGINT NOT NULL, -- foreign key
    merchant_id BIGINT NOT NULL, --foreign key
    transaction_type VARCHAR(100) NOT NULL,
    amount NUMERIC(18,2) NOT NULL, -- positive number
    transaction_time TIMESTAMP WITH TIME ZONE NOT NULL,
    transaction_status VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transactions_accounts
        FOREIGN KEY (account_id)
        REFERENCES accounts(account_id),
    
    CONSTRAINT fk_transactions_merchants
        FOREIGN KEY (merchant_id)
        REFERENCES merchants(merchant_id),

    CONSTRAINT chk_transaction_amount_non_negative
        CHECK (amount > 0)      
);

/* loans table */
CREATE TABLE IF NOT EXISTS loans (
    loan_id BIGSERIAL PRIMARY KEY, -- each loans unique number
    customer_id BIGINT NOT NULL, --foreign key
    loan_amount NUMERIC(18,2) NOT NULL, --positive number 
    loan_status VARCHAR(100) NOT NULL,
    interest_rate NUMERIC(5,2) NOT NULL,
    issued_date DATE,

    CONSTRAINT fk_loans_customers
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT chk_loan_ammount_non_negative
        CHECK (loan_amount >= 0)
);