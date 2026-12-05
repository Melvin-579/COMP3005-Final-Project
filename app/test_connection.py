from db import get_connection

# Connect to the database
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT current_database();")
        print("Connected to:", cur.fetchone()[0])