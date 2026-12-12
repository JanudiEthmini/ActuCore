
import sqlite3

# Connect to database
conn = sqlite3.connect("actucore.db")

# Create cursor
cursor = conn.cursor()

# Create policy table
cursor.execute("""
CREATE TABLE IF NOT EXISTS policies (
    policy_id INTEGER PRIMARY KEY AUTOINCREMENT,
    policyholder TEXT NOT NULL,
    insurance_type TEXT NOT NULL,
    start_date TEXT NOT NULL,
    sum_insured REAL NOT NULL,
    annual_premium REAL NOT NULL,
    status TEXT NOT NULL
)
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS claims (
        claim_id INTEGER PRIMARY KEY AUTOINCREMENT,
        policy_id INTEGER NOT NULL,
        insurance_type TEXT NOT NULL,
        claim_date TEXT NOT NULL,
        claim_amount REAL NOT NULL CHECK(claim_amount > 0),
        paid_amount REAL NOT NULL CHECK(paid_amount >= 0),
        CHECK(paid_amount <= claim_amount),
        FOREIGN KEY (policy_id)
            REFERENCES policies(policy_id)
            ON DELETE RESTRICT
    )
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Policy database created successfully!")
