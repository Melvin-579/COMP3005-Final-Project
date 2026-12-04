from db import get_connection

from psycopg.errors import UniqueViolation
from psycopg.errors import CheckViolation


# input function to register a member
def register_member():
    print("============ Member Registration ===================")
    print("WELCOME TO FITNESS CLUB!")
    print("Enter your information below to get started!\n")

    first_name = input("First name: ")
    last_name = input("Last name: ")
    email = input("Email: ")
    date_of_birth = input("Date of birth (YYYY-MM-DD): ")
    gender = input("Gender: ")
    phone_number = input("Phone number: ")
    query = """
        INSERT INTO Member (
            first_name,
            last_name,
            email,
            date_of_birth,
            gender,
            phone_number
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING member_id;
    """
    values = (
        first_name,
        last_name,
        email,
        date_of_birth,
        gender,
        phone_number
    )
    try:
        # execute the query after connecting to the database
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                new_member_id = cur.fetchone()[0]

        print(f"Member registered successfully! Member ID: {new_member_id}")
    except UniqueViolation:
        print("Error: A member with this email already exists.")

# Input function to update an existing member
def update_member():
    print("========= Update Member Profile =========")

    member_id = input("Enter Member ID: ")
    first_name = input("New first name: ")
    last_name = input("New last name: ")
    email = input("New email: ")
    phone_number = input("New phone number: ")
    query = """
        UPDATE Member
        SET first_name = %s,
        last_name = %s,
        email = %s,
        phone_number = %s
        WHERE member_id = %s
        RETURNING member_id;
    """
    values = (
        first_name,
        last_name,
        email,
        phone_number,
        member_id
    )
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                updated_member = cur.fetchone()

        if updated_member:
            print("Member profile updated successfully!")
        else:
            print("Error: Member not found.")

    except UniqueViolation:
        print("Error: That email address is already registered.")


# Input function to update a member's fitness goal 
def update_fitness_goal():
    print("========= Update Fitness Goal =========")

    goal_id = input("Enter Goal ID: ")
    target_value = input("Enter new target value: ")
    query = """
        UPDATE FitnessGoal
        SET target_value = %s
        WHERE goal_id = %s
        RETURNING goal_id;
    """
    values = (
        target_value,
        goal_id
    )
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                updated_fitness_goal = cur.fetchone()

        if updated_fitness_goal:
            print("Member fitness goal updated successfully!")
        else:
            print("Error: goal not found.")
    
    except CheckViolation:
        print("Error: Target value must be greater than zero.")









if __name__ == "__main__":
    update_member()