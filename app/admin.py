from db import get_connection
from psycopg.errors import CheckViolation, ForeignKeyViolation

def record_payment():
    print("\n========= Record Payment =========")
    invoice_id = input("Invoice ID: ")
    amount = input("Amount: ")
    method = input("Payment method (Cash/Credit Card/Debit Card/Bank Transfer): ")

    insert = """INSERT INTO Payment (invoice_id, amount, payment_method, status, paid_at)
                VALUES (%s, %s, %s, 'Completed', CURRENT_TIMESTAMP)
                RETURNING payment_id;"""

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(insert, (invoice_id, amount, method))
                payment_id = cur.fetchone()[0]
                cur.execute("SELECT invoice_status FROM Invoice WHERE invoice_id = %s", (invoice_id,))
                status = cur.fetchone()[0]

        print(f"Payment {payment_id} recorded.")
        print(f"Invoice {invoice_id} is now: {status}")



    except ForeignKeyViolation:
        print("Error: there is no invoice with that ID.")
    except CheckViolation:
        print("Error: the amount or payment method is not valid.")
