from db import get_connection
from psycopg.errors import UniqueViolation, CheckViolation

#Register a trainer
def register_trainer():
    print("========= Trainer Registration =========")
    print("Welcome To The Fitness Club Staff Portal")
    print("Enter trainer information below:\n")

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

#update an existing trainer
def update_trainer():
    print("========= Update Trainer Profile =========")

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
    print("========= Add Trainer Availability =========")

    trainer_id = input("Enter Trainer ID: ")
    available_date = input("Available Date (YYYY-MM-DD): ")
    start_time = input("Start Time (HH:MM): ")
    end_time = input("End Time (HH:MM): ")
    
    query = """
        INSERT INTO TrainerAvailability (
            trainer_id, 
            available_date, 
            start_time, 
            end_time
        )
        VALUES (%s, %s, %s, %s)
        RETURNING availability_id;
    """
    values = (trainer_id, available_date, start_time, end_time)
    
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                new_availability_id = cur.fetchone()[0]

        print(f"Availability added successfully! Availability ID: {new_availability_id}")

    #End time > start time    
    except CheckViolation:
        print("Error: End time must be after start time.")
    except Exception as e:
        print(f"An error occurred: {e}")

#enroll member in a class
def enroll_member_in_class():
    print("========= Enroll Member in Class =========")

    member_id = input("Enter Member ID: ")
    class_id = input("Enter Class ID: ")
    # Automatically get today's date for enrollment
    enrollment_date = date.today().strftime('%Y-%m-%d') 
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
    except Exception as e:
        print(f"An error occurred: {e} (Check if the Member and Class IDs exist)")

#update class attendance
def mark_class_attendance():
    print("========= Mark Class Attendance =========")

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

#Test function
if __name__ == "__main__":
    
    #register_trainer()
    # update_trainer()
    add_trainer_availability()
    # Test class enrollment (Make sure you have a valid Member ID and Class ID first!) from admin module
    # enroll_member_in_class()
    
    # Test marking attendance
    # mark_class_attendance()