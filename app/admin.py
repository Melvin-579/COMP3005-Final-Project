from db import get_connection
from psycopg.errors import CheckViolation, ForeignKeyViolation, InvalidTextRepresentation
from decimal import Decimal, InvalidOperation

def _conflict_helper(cur, column, resource_id, class_date, start_time, end_time, exclude_class_id=None):
    #helper class to make sure rooms and trainers are not double booked
    if column not in ("room_id", "trainer_id"):
        raise ValueError("unknown resource column")
    sql = f"""SELECT class_name, start_time, end_time
              FROM FitnessClass
              WHERE {column} = %s
              AND class_date = %s
              AND start_time < %s
              AND end_time > %s"""
    params = [resource_id, class_date, end_time, start_time]
    if exclude_class_id is not None:
        sql += " AND class_id <> %s"
        params.append(exclude_class_id)
    cur.execute(sql, params)
    return cur.fetchone()

def record_payment():
    print("\n========= Record Payment =========")
    #get input
    invoice_id = input("Invoice ID: ")

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""SELECT i.invoice_status, COALESCE((SELECT SUM(amount) FROM InvoiceLineItem
                            WHERE invoice_id = i.invoice_id), 0),
                            COALESCE((SELECT SUM(amount) FROM Payment
                            WHERE invoice_id = i.invoice_id
                            AND status = 'Completed'), 0)
            FROM Invoice i
            WHERE i.invoice_id = %s""", (invoice_id,))
            row = cur.fetchone()

    if row is None:
        print("Error: invoice not found.")
        return

    invoice_status, owed, paid = row
    remaining = owed - paid
    print(f"Owed:       {owed:.2f}")
    print(f"Paid:       {paid:.2f}")
    print(f"Outstanding:{max(remaining, Decimal('0')):.2f}")

    if invoice_status == "Cancelled" or remaining <= 0:
        print ("Error: this invoice cannot accept a payment.")
        return

    amount = Decimal(input("Amount: ").strip())

    if not amount.is_finite() or amount <= 0:
        print("Error: amount must be greater than zero.")
        return
    if amount.as_tuple().exponent < -2:
        print("Error: use at most two decimal places.")
        return
    if amount > remaining:
        print(f"Error: amount cannot exceed {remaining:.2f}.")
        return

    methods = {
        "cash":"Cash",
        "credit card": "Credit Card",
        "debit card": "Debit Card",
        "bank transfer": "Bank Transfer",
    }

    method = methods.get(
        input("Payment method (Cash/Credit Card/Debit card/ Bank Transfer): ").strip().lower()
    )

    if method is None:
        print("Error: invalid payment method.")
        return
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
                cur.execute("SELECT invoice_status FROM Invoice WHERE invoice_id = %s",(invoice_id,))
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
               #Get class informatin from the class_id that was passed.
               cur.execute("""SELECT class_date, start_time, end_time, class_capacity
                               FROM FitnessClass WHERE class_id = %s""", (class_id,),
                )

               row = cur.fetchone()
               #no row with this name found"
               if row is None:
                   print("Error: Class not found")
                   return

               class_date, start_time, end_time, class_capacity = row

               #Get capacity from room to see if the class can be put in this room
               cur.execute("SELECT capacity FROM Room WHERE room_id = %s", (room_id,))
               room = cur.fetchone()
               if room is None:
                   print("Error: there is no room with that ID.")
                   return
               if class_capacity > room[0]:
                   print(f"Error: class capacity {class_capacity} exceeds room capacity {room[0]}.")
                   return

               clash = _conflict_helper(cur, "room_id", room_id, class_date, start_time, end_time, class_id)

               if clash:
                   print(f"Room already booked: {clash[0]} from {clash[1]} to {clash[2]}.")
                   return

               cur.execute("UPDATE FitnessClass SET room_id = %s WHERE class_id = %s", (room_id, class_id))

       print(f"Class {class_id} moved to room {room_id}.")
   except ForeignKeyViolation:
       print("Error: There is no room with that ID.")


def create_class():
    print("\n========= Create Class =========")
    class_name = input("Class name: ")
    trainer_id = input("Trainer ID: ")
    room_id = input ("Room ID: ")
    class_date = input("Date (YYYY-MM-DD):")
    start_time = input("Start time (HH:MM): ")
    end_time = input("End time (HH:MM): ")
    capacity = input("Capacity: ")

    try:
        capacity = int(capacity)
    except ValueError:
        print("Error: Capacity must be whole number.")
        return

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT capacity FROM Room Where room_id = %s", (room_id,))
                row = cur.fetchone()
                if row is None:
                    print("Error: there is no room with that ID.")
                    return
                if capacity > row[0]:
                    print(f"Error: capacity {capacity} exceeds room capacity {row[0]}.")
                    return

                if _conflict_helper(cur, "room_id", room_id, class_date, start_time, end_time):
                    print("Room already booked at this time.")
                    return

                if _conflict_helper(cur, "trainer_id", trainer_id, class_date, start_time, end_time):
                    print("Trainer occupied at that time.")
                    return

                cur.execute("""INSERT INTO FitnessClass
                               (class_name, trainer_id, room_id, class_date,
                               start_time, end_time, class_capacity)
                               VALUES (%s, %s, %s, %s, %s, %s, %s)
                               RETURNING class_id""", (class_name, trainer_id, room_id, class_date, start_time, end_time, capacity))
                new_id = cur.fetchone()[0]

        print(f"Class {new_id} created in room {room_id}.")
    except ForeignKeyViolation:
        print("Error: there is no trainer with that ID.")
    except CheckViolation:
        print("Error: end time must be after start time.")

def log_maintenance():
    print("\n========= Log Equipment Issue =========")
    equipment_id = input("Equipment ID: ")
    description = input("Issue description: ")

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                #status starts as open and logged_at to now, no need to change those two
                cur.execute("""INSERT INTO MaintenanceRecord (equipment_id, issue_description)
                               VALUES (%s, %s) RETURNING maintenance_id""", (equipment_id, description))
                maintenance_id = cur.fetchone()[0]

                #Making the machine be "under repair"
                cur.execute("UPDATE Equipment SET equipment_status = 'Under Repair' WHERE equipment_id = %s", (equipment_id,))
        print(f"Maintenance record {maintenance_id} logged; equipment {equipment_id} is now under repair.")
    except ForeignKeyViolation:
        print("Error: there is no equipment with that ID.")

def resolve_maintenance():
    print("\n========= Resolve Maintenance =========")
    maintenance_id = input("Maintenance ID: ")
    notes = input("Notes (optional): ")

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""UPDATE MaintenanceRecord
                               SET maintenance_status = 'Resolved',
                                   resolved_at = CURRENT_TIMESTAMP,
                                   maintenance_notes = %s
                               WHERE maintenance_id = %s
                               AND maintenance_status <> 'Resolved'""", (notes or None, maintenance_id))

                if cur.rowcount == 0:
                    print("Error: no open record with that ID, may have already been resolved")
                    return

                cur.execute("""UPDATE Equipment SET equipment_status = 'Operational'
                               WHERE equipment_id = (SELECT equipment_id FROM MaintenanceRecord WHERE maintenance_id = %s)
                               AND NOT EXISTS (SELECT 1 FROM MaintenanceRecord m WHERE m.equipment_id = Equipment.equipment_id
                               AND m.maintenance_status <> 'Resolved')""",(maintenance_id,))

        print(f"Maintenance record {maintenance_id} resolved.")
    except CheckViolation:
        print("Error: that record could not be resolved")

def list_maintenance():
    print("\n========= Maintenance Log =========")
    equipment_id = input("Equipment ID: (keep blank to see all): ").strip()

    query = """SELECT m.maintenance_id, e.equipment_name, m.maintenance_status, m.logged_at, m.resolved_at, m.issue_description
               FROM MaintenanceRecord m
               JOIN Equipment e on e.equipment_id = m.equipment_id"""

    params = ()
    if equipment_id:
        query += " WHERE m.equipment_id = %s"
        params = (equipment_id,)
    query += " ORDER BY m.logged_at DESC"

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            rows = cur.fetchall()

    if not rows:
        print("No maintenance records for that equipment.")
        return

    for mid, name, status, logged, resolved, issue in rows:
        print(f"{mid:>3} {name:<16} {status:<12} logged {logged:%Y-%m-%d} {issue[:40]}")


def generate_invoice():
    print("\n========= Generate Invoice =========")
    member_id = input("Member ID: ")
    due_date = input("Due date (YYYY-MM-DD): ")

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""INSERT INTO Invoice (member_id, due_date)
                               VALUES (%s, %s) RETURNING invoice_id""", (member_id, due_date))
                invoice_id = cur.fetchone()[0]

        print(f"Invoice {invoice_id} created for member {member_id}, due {due_date}.")
    except ForeignKeyViolation:
        print("Error: there is no member with that ID.")
    except InvalidTextRepresentation:
        print("Error: the due date must be in format YYYY-MM-DD.")


def view_rooms():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""SELECT r.room_number, r.room_type, r.capacity,
            CASE
                WHEN EXISTS(
                    SELECT 1 FROM FitnessClass c
                    WHERE c.room_id = r.room_id
                    AND c.class_status = 'Scheduled'
                    AND (
                        c.class_date > CURRENT_DATE
                        OR (c.class_date = CURRENT_DATE AND c.end_time > LOCALTIME)
                    )
            ) THEN 'Scheduled'
            ELSE 'Available'
            END AS room_status
            FROM Room r
            ORDER BY r.room_number""")

            rows = cur.fetchall()
    for number, room_type, capacity, status in rows:
        print(f"Room {number} | {room_type} | Capacity: {capacity} | {status}")


def add_line_item():
    print("\n========= Add Invoice Line Item =========")
    invoice_id = input("Invoice ID: ")
    description = input("Description: ")
    amount = input("Amount: ")

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT COALESCE(MAX(line_no), 0) + 1 FROM InvoiceLineItem WHERE invoice_id = %s", (invoice_id,))
                line_no = cur.fetchone()[0]

                cur.execute("""INSERT INTO InvoiceLineItem (invoice_id, line_no, description, amount)
                               VALUES (%s, %s, %s, %s)""", (invoice_id, line_no, description, amount))
        print(f"Line {line_no} added to invoice {invoice_id}: {description}, {amount}.")
    except ForeignKeyViolation:
        print("Error: there is no invoice with that ID.")
    except CheckViolation:
        print("Error: the amount cannot be negative.")
    except InvalidTextRepresentation:
        print("Error: the amount must be a number.")

def view_invoice():
    print("\n========= Invoice Summary =========")
    invoice_id = input("Invoice ID: ")

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""SELECT i.invoice_id, m.first_name || ' ' || m.last_name, i.due_date, i.invoice_status,
                                COALESCE((SELECT SUM(amount) FROM InvoiceLineItem
                                          WHERE invoice_id = i.invoice_id), 0),
                                COALESCE((SELECT SUM(amount) FROM Payment
                                          WHERE invoice_id = i.invoice_id
                                          AND status = 'Completed'), 0)
                           FROM Invoice i
                           JOIN Member m ON m.member_id = i.member_id
                           WHERE i.invoice_id = %s""", (invoice_id,))
            row = cur.fetchone()

            if row is None:
                print("Error: there is no invoice with that ID.")
                return

            inv, member, due, status, owed, paid = row
            print(f"Invoice {inv} member: {member}")
            print(f"due {due} status: {status}")
            print(f"owed {owed} paid {paid} outstanding {owed-paid}")


def admin_menu():
    while True:
        print("\n =========== Admin menu ==============")
        print("1. Record Payment")
        print("2. Assign Room")
        print("3. Create Class")
        print("4. Log Maintenance")
        print("5. Resolve Maintenance")
        print("6. List Maintenance")
        print("7. Generate Invoice")
        print("8. View Invoice")
        print("9. Add item to invoice")
        print("10.View Rooms")
        print("0 Exit")

        choice = input("\nEnter your choice: ")
        
        if choice == "1":
            record_payment()
        elif choice == "2":
            assign_room()
        elif choice == "3":
            create_class()
        elif choice == "4":
            log_maintenance()
        elif choice == "5":
            resolve_maintenance()
        elif choice == "6":
            list_maintenance()
        elif choice == "7":
            generate_invoice()
        elif choice == "8":
            view_invoice()
        elif choice == "9":
            add_line_item()
        elif choice == "10":
            view_rooms()
        elif choice == "0":
            print("Exiting Admin Menu...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    admin_menu()
