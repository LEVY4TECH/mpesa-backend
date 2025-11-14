from database.db import get_db_connection

def create_tables():
    conn = get_db_connection()
    print("Connected to:", conn.dsn)
    cur = conn.cursor()

    # Create payments table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS payments (
        id SERIAL PRIMARY KEY,
        phone VARCHAR(15),
        amount NUMERIC(10,2),
        result TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    # You can add more tables here later if needed
    # Example: users table, transactions table, logs, etc.

    conn.commit()
    cur.close()
    conn.close()
    print("All tables created successfully!")

if __name__ == "__main__":
    create_tables()
