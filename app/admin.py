from db import get_connection
from psycopg.errors import CheckViolation, ForeignKeyViolation

def record_payment():
    print("\n========= Record Payment =========")
    #get input
    invoice_id = input("Invoice ID: ")
    amount = input("Amount: ")
    method = input("Payment method (Cash/Credit Card/Debit Card/Bank Transfer): ")

    #prepares the query to insert the payment
    insert = """INSERT INTO Payment (invoice_id, amount, payment_method, status, paid_at)
                VALUES (%s, %s, %s, 'Completed', CURRENT_TIMESTAMP)
                RETURNING payment_id;"""

    try:
        #connect with the database and begin making changes
        with get_connection() as conn:
            with conn.cursor() as cur:
                #execute the things we set up beforehand
                cur.execute(insert, (invoice_id, amount, method))
                #get payment_id and status of invoice
                payment_id = cur.fetchone()[0]
                cur.execute("SELECT invoice_status FROM Invoice WHERE invoice_id = %s", (invoice_id,))
                status = cur.fetchone()[0]

        #confirmation messages
        print(f"Payment {payment_id} recorded.")
        print(f"Invoice {invoice_id} is now: {status}")


    #error handling
    except ForeignKeyViolation:
        print("Error: there is no invoice with that ID.")
    except CheckViolation:
        print("Error: the amount or payment method is not valid.")


def assign_room():
   print("\n========= Assign Room to Class =========")
   class_id = input("Class ID: ")
   room_id = input("Room ID: ")

   try:
       with get_connection() as conn:
           with conn.cursor() as cur:
               cur.execute("SELECT class_date, start_time, end_time FROM FitnessClass WHERE class_id = %s", (class_id,))
               row = cur.fetchone()
               if row is None:
                   print("Error: Class not found.")
                   return
               class_date, start_time, end_time = row

               cur.execute("""SELECT class_name, start_time, end_time
                              FROM FitnessClass
                              WHERE room_id = %s
                              AND class_id <> %s AND class_date = %s
                              AND start_time < %s
                              AND end_time > %s""", (room_id, class_id, class_date, end_time, start_time))

               clash = cur.fetchone()
               if clash:
                   print(f"Room alraedy booked: {clash[0]} from {clash[1]} to {clash[2]}.")
                   return

               cur.execute("UPDATE FitnessClass SET room_id = %s WHERE class_id = %s", (room_id, class_id))

       print(f"Class {class_id} moved to room {room_id}.")
   except ForeignKeyViolation:
       print("Error: There is no room wit that ID.")
