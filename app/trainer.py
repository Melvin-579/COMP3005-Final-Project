from db import get_connection
from psycopg.errors import UniqueViolation, CheckViolation, ForeignKeyViolation, InvalidTextRepresentation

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
    print("\n========= Trainer PTSessions and Classes =========")
    trainer_id = input("Enter Trainer ID: ")

    #pt sessions query
    pt_query = """
        SELECT 
            'PT Session' AS type, 
            availability_date AS date, 
            start_time, 
            end_time, 
            status
        FROM PTSession
        WHERE trainer_id = %s;
    """
    #Fitness classes query
    class_query = """
        SELECT 
            'Class: ' || class_name AS type, 
            class_id,
            class_date AS date, 
            start_time, 
            end_time, 
            class_status AS status
        FROM FitnessClass
        WHERE trainer_id = %s;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                #Fetch PT Sessions
                cur.execute(pt_query, (trainer_id,))
                pt_sessions = cur.fetchall()

                #Fetch Classes
                cur.execute(class_query, (trainer_id,))
                classes = cur.fetchall()

        print("\n====== Scheduled Sessions & Classes ========")
        if not pt_sessions and not classes:
            print("No scheduled sessions or Fitness classes found.")
            return

        # Print PT Sessions
        for session in pt_sessions:
            print(f"[{session[0]}] Date: {session[1]} | Time: {session[2]} - {session[3]} | Status: {session[4]}")
            
        # Print Classes
        for cls in classes:
            print(f"[{cls[0]}] Date: {cls[1]} | Time: {cls[2]} - {cls[3]} | Status: {cls[4]}")

    except Exception as e:
        print(f"An error occurred while fetching the schedule: {e}")

#member lookup function
def member_lookup():
    print("\n========= Member Lookup =========")
    search_name = input("Enter Member's first or last name to search: ")

    member_query = """
        SELECT member_id, first_name, last_name, email 
        FROM Member
        WHERE first_name ILIKE %s OR last_name ILIKE %s;
    """
    search_term = f"%{search_name}%"

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(member_query, (search_term, search_term))
                members = cur.fetchall()

        if not members:
            print("No members found matching that name.")
            return

        #Display found members
        print("\n--- Found Members ---")
        for m in members:
            print(f"ID: {m[0]} | Name: {m[1]} {m[2]} | Email: {m[3]}")
        
        #Ask which member to view details for
        target_id = input("\nEnter the Member ID to view their details: ")

        #Fetch Active Goal
        goal_query = """
            SELECT goal_type, target_value 
            FROM FitnessGoal 
            WHERE member_id = %s AND status = 'Active';
        """
        
        #Fetch Latest Metric
        metric_query = """
            SELECT weight_lbs, running_distance_km, recorded_at
            FROM HealthMetric 
            WHERE member_id = %s 
            ORDER BY recorded_at DESC LIMIT 1;
        """

        with get_connection() as conn:
            with conn.cursor() as cur:
                #Get Goal
                cur.execute(goal_query, (target_id,))
                goal = cur.fetchone()
                
                #Get Metric
                cur.execute(metric_query, (target_id,))
                metric = cur.fetchone()

        print(f"\n--- Details for Member ID {target_id} ---")
        
        if goal:
            print(f"Current Active Goal: {goal[0]} (Target: {goal[1]})")
        else:
            print("Current Active Goal: None")

        if metric:
            weight = metric[0] if metric[0] else "N/A"
            distance = metric[1] if metric[1] else "N/A"
            print(f"Latest Metric: Weight: {weight} lbs | Distance: {distance} km (Recorded: {metric[2]})")
        else:
            print("Latest Metric: None recorded")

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
        print("2. Update Trainer Profile")
        print("3. Set Availability")
        print("4. View Schedule")
        print("5. Member Lookup")
        print("6. Enroll Member in class")
        print("7. Mark Class Attendance")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_trainer()
        elif choice == "2":
            update_trainer()
        elif choice == "3":
            add_trainer_availability()
        elif choice == "4":
            view_trainer_pt_class()
        elif choice == "5":
            member_lookup()
        elif choice == "6":
            enroll_member_in_class()
        elif choice == "7":
            mark_class_attendance()
        elif choice == "0":
            print("Exiting Trainer Management...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    trainer_menu()