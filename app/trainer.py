from db import get_connection
from psycopg.errors import UniqueViolation, CheckViolation, ForeignKeyViolation, InvalidTextRepresentation

from member import view_member_dashboard

import datetime

#Register a trainer
def register_trainer():
    print("\n========= Trainer Registration =========")
    print("Welcome To The Fitness Club Staff Portal")
    print("\nEnter trainer information below:\n")

    first_name = input("First name: ")
    last_name = input("Last name: ")
    email = input("Email: ")
    phone_number = input("Phone number: ")
    specialization = input("Specialization: ")
    hire_date = input("Hire date (YYYY-MM-DD): ")

    query = """
        INSERT INTO Trainer (
            first_name, 
            last_name, 
            email, 
            phone_number, 
            specialization, 
            hire_date
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING trainer_id;
    """
    values = (
        first_name,
        last_name,
        email,
        phone_number,
        specialization,
        hire_date
    )

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                new_trainer_id = cur.fetchone()[0]
        print(f"Trainer registered successfully! Trainer ID: {new_trainer_id}")
    except UniqueViolation:
        print("Error: A trainer with this email already exists.")
    except Exception as e:
        print(f"An error has occured: {e}")


# View all registered trainers
def view_all_trainers():
    print("\n========= Registered Trainers =========")

    query = """
        SELECT
            trainer_id,
            first_name,
            last_name,
            email,
            phone_number,
            specialization,
            hire_date
        FROM Trainer
        ORDER BY trainer_id;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                trainers = cur.fetchall()

        if not trainers:
            print("No trainers are currently registered.")
            return

        for trainer in trainers:
            print(f"\nTrainer ID: {trainer[0]}")
            print(f"Name: {trainer[1]} {trainer[2]}")
            print(f"Email: {trainer[3]}")
            print(f"Phone Number: {trainer[4]}")
            print(f"Specialization: {trainer[5]}")
            print(f"Hire Date: {trainer[6]}")
            print("--------------------------------")

    except Exception as e:
        print(f"An error occurred: {e}")



#update an existing trainer
def update_trainer():
    print("\n========= Update Trainer Profile =========")

    trainer_id = input("Enter Trainer ID: ")
    phone_number = input("New phone number: ")
    specialization = input("New specialization: ")

    query = """
        UPDATE Trainer
        SET phone_number = %s,
        specialization = %s
        WHERE trainer_id = %s
        RETURNING trainer_id;
    """
    values = (
        phone_number,
        specialization,
        trainer_id
    )

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                updated_trainer = cur.fetchone()

        if updated_trainer:
            print("Trainer profile updated successfully!")
        else:
            print("Error: Trainer not found.")

    except Exception as e:
        print(f"An error occurred: {e}")

#Trainer availability table
def add_trainer_availability():
    print("\n========= Add Trainer Availability =========")

    trainer_id = input("Enter Trainer ID: ")
    available_date = input("Available Date (YYYY-MM-DD): ")
    start_time = input("Start Time (HH:MM): ")
    end_time = input("End Time (HH:MM): ")

    #check for overlapping times
    overlap_query = """
        SELECT availability_id 
        FROM TrainerAvailability
        WHERE trainer_id = %s 
          AND available_date = %s
          AND (start_time, end_time) OVERLAPS (%s::time, %s::time);
    """
    
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                #check if overlap exists
                cur.execute(overlap_query, (trainer_id, available_date, start_time, end_time))
                overlap = cur.fetchone()

                if overlap:
                    print("Error: This availability overlaps with an existing time window.")
                    return

                #no overlap
                insert_query = """
                    INSERT INTO TrainerAvailability (
                    trainer_id, available_date, start_time, end_time)
                    Values (%s, %s, %s, %s)
                    RETURNING availability_id;
                """
                cur.execute(insert_query, (trainer_id, available_date, start_time, end_time))
                new_availability_id = cur.fetchone()[0]
                conn.commit()

        print(f"Availability added successfully! Availability ID: {new_availability_id}")

    #End time > start time    
    except CheckViolation:
        print("Error: End time must be after start time.")
    except ForeignKeyViolation:
        print("Error: Trainer ID does not exist")
    except Exception as e:
        print(f"An error occurred: {e}")

#view trainer schedule

def view_trainer_pt_class():
    print("\n========= Trainer PT Sessions and Classes =========")
    trainer_id = input("Enter Trainer ID: ")

    # Get the trainer's PT sessions
    pt_query = """
        SELECT
            session_id,
            availability_date,
            start_time,
            end_time,
            status
        FROM PTSession
        WHERE trainer_id = %s
        ORDER BY availability_date, start_time;
    """

    # Get the fitness classes taught by the trainer
    class_query = """
        SELECT
            class_id,
            class_name,
            room_id,
            class_date,
            start_time,
            end_time,
            class_status
        FROM FitnessClass
        WHERE trainer_id = %s
        ORDER BY class_date, start_time;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                # Fetch PT sessions
                cur.execute(pt_query, (trainer_id,))
                pt_sessions = cur.fetchall()

                # Fetch fitness classes
                cur.execute(class_query, (trainer_id,))
                classes = cur.fetchall()

        # Display PT sessions
        print("\n========= Personal Training Sessions =========")

        if pt_sessions:
            for session in pt_sessions:
                print(f"\nSession ID: {session[0]}")
                print(f"Date: {session[1]}")
                print(f"Time: {session[2]} - {session[3]}")
                print(f"Status: {session[4]}")
        else:
            print("No PT sessions found.")

        # Display fitness classes
        print("\n========= Fitness Classes =========")

        if classes:
            for cls in classes:
                print(f"\nClass ID: {cls[0]}")
                print(f"Class Name: {cls[1]}")
                print(f"Room ID: {cls[2]}")
                print(f"Date: {cls[3]}")
                print(f"Time: {cls[4]} - {cls[5]}")
                print(f"Status: {cls[6]}")
        else:
            print("No fitness classes found.")

    except Exception as e:
        print(f"An error occurred while fetching the schedule: {e}")



# Enroll a member in a personal training session
def enroll_member_in_pt_session():
    print("\n========= Book PT Session =========")

    member_id = input("Enter Member ID: ").strip()
    trainer_id = input("Enter Trainer ID: ").strip()
    session_date = input("Session Date (YYYY-MM-DD): ").strip()
    room_id = input("Enter Room ID: ").strip()
    start_time = input("Start Time (HH:MM): ").strip()
    end_time = input("End Time (HH:MM): ").strip()

    # Validate IDs and date/time formats
    from datetime import datetime

    if not all(value.isdigit() for value in (member_id, trainer_id, room_id)):
        print("Error: IDs must be positive integers.")
        return

    if not all(int(value) > 0 for value in (member_id, trainer_id, room_id)):
        print("Error: IDs must be positive integers.")
        return

    try:
        datetime.strptime(session_date, "%Y-%m-%d")
        start = datetime.strptime(start_time, "%H:%M").time()
        end = datetime.strptime(end_time, "%H:%M").time()
    except ValueError:
        print("Error: Invalid date or time format.")
        return

    if end <= start:
        print("Error: End time must be after start time.")
        return

    availability_query = """
        SELECT availability_id
        FROM TrainerAvailability
        WHERE trainer_id = %s
          AND available_date = %s
          AND start_time <= %s
          AND end_time >= %s;
    """

    conflict_query = """
        SELECT session_id
        FROM PTSession
        WHERE availability_date = %s
          AND status = 'Scheduled'
          AND start_time < %s
          AND end_time > %s
          AND (
              trainer_id = %s
              OR member_id = %s
              OR room_id = %s
          );
    """

    class_conflict_query = """
        SELECT class_id
        FROM FitnessClass
        WHERE class_date = %s
          AND class_status = 'Scheduled'
          AND start_time < %s
          AND end_time > %s
          AND (trainer_id = %s OR room_id = %s);
    """

    insert_query = """
        INSERT INTO PTSession (
            member_id,
            trainer_id,
            availability_date,
            room_id,
            start_time,
            end_time,
            status
        )
        VALUES (%s, %s, %s, %s, %s, %s, 'Scheduled')
        RETURNING session_id;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                # Trainer must be available for the entire session
                cur.execute(
                    availability_query,
                    (trainer_id, session_date, start_time, end_time)
                )

                if cur.fetchone() is None:
                    print("Error: Trainer is not available at this time.")
                    return

                # Trainer, member and room cannot have conflicting sessions
                cur.execute(
                    conflict_query,
                    (session_date, end_time, start_time,
                     trainer_id, member_id, room_id)
                )

                if cur.fetchone() is not None:
                    print("Error: Trainer, member or room is already booked.")
                    return

                # Trainer and room cannot clash with a fitness class
                cur.execute(
                    class_conflict_query,
                    (session_date, end_time, start_time,
                     trainer_id, room_id)
                )

                if cur.fetchone() is not None:
                    print("Error: Trainer or room has a fitness class at this time.")
                    return

                # Create the booking
                cur.execute(
                    insert_query,
                    (member_id, trainer_id, session_date,
                     room_id, start_time, end_time)
                )

                new_session_id = cur.fetchone()[0]

        print(f"PT Session booked successfully! Session ID: {new_session_id}")

    except Exception as e:
        print(f"An error occurred while booking the session: {e}")



# Search for a member and view their details
def member_lookup():
    print("\n========= Member Lookup =========")

    search_name = input("Enter Member's first or last name: ").strip()

    member_query = """
        SELECT member_id, first_name, last_name, email
        FROM Member
        WHERE first_name ILIKE %s OR last_name ILIKE %s
        ORDER BY member_id;
    """

    search_term = f"%{search_name}%"

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(member_query, (search_term, search_term))
                members = cur.fetchall()

        if not members:
            print("No members found.")
            return

        # Display matching members
        print("\n--- Found Members ---")

        for m in members:
            print(f"ID: {m[0]} | Name: {m[1]} {m[2]} | Email: {m[3]}")

        target_id = input("\nEnter Member ID to view: ").strip()

        if not target_id.isdigit():
            print("Invalid Member ID.")
            return

        target_id = int(target_id)

        # Verify the member was included in the search results
        if not any(m[0] == target_id for m in members):
            print("Member ID not found in search results.")
            return

        # Reuse the dashboard function from member.py
        view_member_dashboard(target_id)

        # Retrieve registered fitness classes
        class_query = """
            SELECT
                fc.class_name,
                fc.class_date,
                fc.start_time,
                fc.end_time,
                ce.attended
            FROM ClassEnrollment ce
            JOIN FitnessClass fc
                ON ce.class_id = fc.class_id
            WHERE ce.member_id = %s
            ORDER BY fc.class_date, fc.start_time;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(class_query, (target_id,))
                classes = cur.fetchall()

        print("\n========= Registered Fitness Classes =========")

        if classes:
            for cls in classes:
                print(f"\nClass: {cls[0]}")
                print(f"Date: {cls[1]}")
                print(f"Time: {cls[2]} - {cls[3]}")
                print(f"Attended: {'Yes' if cls[4] else 'No'}")
        else:
            print("Member is not registered in any classes.")

    except Exception as e:
        print(f"An error occurred during lookup: {e}")


#enroll member in a class
def enroll_member_in_class():
    print("\n========= Enroll Member in Class =========")

    member_id = input("Enter Member ID: ")
    class_id = input("Enter Class ID: ")

    #Automatically get today's date for enrollment
    enrollment_date = datetime.date.today().strftime('%Y-%m-%d') 
    status = "Enrolled" # Default status
    
    query = """
        INSERT INTO ClassEnrollment (
            member_id, 
            class_id, 
            enrollment_date, 
            status
        )
        VALUES (%s, %s, %s, %s)
        RETURNING enrollment_id;
    """
    values = (member_id, class_id, enrollment_date, status)
    
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                new_enrollment_id = cur.fetchone()[0]

        print(f"Member enrolled successfully! Enrollment ID: {new_enrollment_id}")
        
    except UniqueViolation:
        print("Error: This member is already enrolled in this class.")
    except ForeignKeyViolation:
        print("Error: Invalid Member ID or Class ID. They must exist in the database.")
    except Exception as e:
        print(f"An error occurred: {e} (Check if the Member and Class IDs exist)")

#update class attendance
def mark_class_attendance():
    print("\n========= Mark Class Attendance =========")

    enrollment_id = input("Enter Enrollment ID: ")
    
    query = """
        UPDATE ClassEnrollment
        SET attended = TRUE,
            status = 'Completed'
        WHERE enrollment_id = %s
        RETURNING enrollment_id;
    """
    values = (enrollment_id,)
    
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                updated_enrollment = cur.fetchone()

        if updated_enrollment:
            print("Attendance marked successfully! Status updated to Completed.")
        else:
            print("Error: Enrollment ID not found.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

#Menu
def trainer_menu():
    while True:
        print("\n========= TRAINER MANAGEMENT =========")
        print("1. Register Trainer")
        print("2. View Registered Trainers")
        print("3. Update Trainer Profile")
        print("4. Set Trainer Availability")
        print("5. View Trainer Schedule")
        print("6. Member Lookup")
        print("7. Enroll Member for PT Session")
        print("8. Enroll Member in class")
        print("9. Mark Class Attendance")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_trainer()
        elif choice == "2":
            view_all_trainers()
        elif choice == "3":
            update_trainer()
        elif choice == "4":
            add_trainer_availability()
        elif choice == "4":
            view_trainer_pt_class()
        elif choice == "5":
            member_lookup()
        elif choice == "6":
            enroll_member_in_pt_session()
        elif choice == "7":
            enroll_member_in_class()
        elif choice == "8":
            mark_class_attendance()
        elif choice == "0":
            print("Exiting Trainer Management...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    trainer_menu()