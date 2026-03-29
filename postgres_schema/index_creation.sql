/* seting the schema to banking */
SET search_path TO banking;

/* creating the index for tables */
CREATE INDEX idx_accounts_customer_id ON accounts(customer_id);

CREATE INDEX idx_transcations_account_id ON  transcations(account_id);

CREATE INDEX idx_transcations_merchant_id ON transcations(merchant_id);

CREATE INDEX idx_loans_customer_id ON loans(customer_id);