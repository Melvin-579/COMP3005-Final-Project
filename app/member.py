from db import get_connection

from psycopg.errors import UniqueViolation
from psycopg.errors import CheckViolation, ForeignKeyViolation, InvalidTextRepresentation


# input function to register a member
def register_member():
    print("\n============ Member Registration ===================")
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
    print("\n========= Update Member Profile =========")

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


# View all registered members
def view_all_members():
    print("\n========= REGISTERED MEMBERS =========")

    query = """
        SELECT
            member_id,
            first_name,
            last_name,
            email,
            date_of_birth,
            gender,
            phone_number
        FROM Member
        ORDER BY member_id;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                members = cur.fetchall()

        if not members:
            print("No members are currently registered.")
            return

        # Display each member's information
        for member in members:
            print(f"\nMember ID: {member[0]}")
            print(f"Name: {member[1]} {member[2]}")
            print(f"Email: {member[3]}")
            print(f"Date of Birth: {member[4]}")
            print(f"Gender: {member[5]}")
            print(f"Phone Number: {member[6]}")
            print("--------------------------------")

    except Exception as e:
        print(f"An error occurred while fetching members: {e}")



# Add a new fitness goal to an existing member
def add_fitness_goal():
    print("\n========= ADD FITNESS GOAL =========")

    member_id = input("Enter Member ID: ").strip()

    if not member_id.isdigit():
        print("Invalid Member ID.")
        return

    print("\n1. Weight Loss")
    print("2. Running Distance")

    choice = input("Choose Goal Type: ").strip()

    if choice == "1":
        goal_type = "weight_loss"
    elif choice == "2":
        goal_type = "running_distance"
    else:
        print("Invalid goal type.")
        return


    try:
        target_value = float(input("Enter Target Value: "))

        if target_value <= 0:
            print("Target value must be greater than zero.")
            return

    except ValueError:
        print("Invalid target value.")
        return

    check_query = """
        SELECT member_id
        FROM Member
        WHERE member_id = %s;
    """

    insert_query = """
        INSERT INTO FitnessGoal (
            member_id,
            goal_type,
            target_value,
            status
        )
        VALUES (%s, %s, %s, 'Active')
        RETURNING goal_id;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(check_query, (member_id,))

                if cur.fetchone() is None:
                    print("Member not found.")
                    return

                cur.execute(
                    insert_query,
                    (member_id, goal_type, target_value)
                )

                new_goal_id = cur.fetchone()[0]

        print(f"Fitness goal added successfully! Goal ID: {new_goal_id}")

    except Exception as e:
        print(f"An error occurred while adding the fitness goal: {e}")


# Input function to update a member's fitness goal 
def update_fitness_goal():
    print("\n========= Update Fitness Goal =========")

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


def add_health_metric():
    print("\n========= Add Health Metric =========")

    member_id = input("Enter Member ID: ")
    weight_lbs = input("Enter weight in lbs (optional): ")
    height_cm = input("Enter height in cm (optional): ")
    heart_rate = input("Enter heart rate (optional): ")
    running_distance_km = input("Enter running distance in km (optional): ")
    body_fat_percentage = input("Enter body fat percentage (optional): ")
    
    weight_lbs = weight_lbs or None
    height_cm = height_cm or None
    heart_rate = heart_rate or None
    running_distance_km = running_distance_km or None
    body_fat_percentage = body_fat_percentage or None

    query = """
        INSERT INTO HealthMetric (
            member_id,
            weight_lbs,
            height_cm,
            heart_rate,
            running_distance_km,
            body_fat_percentage
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING metric_id;
    """
    values = (
            member_id,
            weight_lbs,
            height_cm,
            heart_rate,
            running_distance_km,
            body_fat_percentage,
        )
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                new_metric_id = cur.fetchone()[0]

        print(f"Health metric added successfully! Metric ID: {new_metric_id}")

    except CheckViolation:
        print("Error: Invalid health measurement values.")

    except ForeignKeyViolation:
        print("Error: Member ID does not exist.")

    except InvalidTextRepresentation:
        print("Error: Please enter valid numeric values.")
    


def view_health_history():
    print("\n========= Member Health History =========")

    member_id = input("Enter Member ID: ")

    query = """
        SELECT
            metric_id,
            weight_lbs,
            height_cm,
            heart_rate,
            running_distance_km,
            body_fat_percentage,
            recorded_at
        FROM HealthMetric
        WHERE member_id = %s
        ORDER BY recorded_at DESC, metric_id DESC;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (member_id,))
            records = cur.fetchall()

    if records:
        for record in records:
            print("\n--------------------------------")
            print(f"Metric ID: {record[0]}")
            print(f"Weight: {record[1]} lbs" if record[1] is not None else "Weight: N/A")
            print(f"Height: {record[2]} cm" if record[2] is not None else "Height: N/A")
            print(f"Heart Rate: {record[3]} bpm" if record[3] is not None else "Heart Rate: N/A")
            print(f"Running Distance: {record[4]} km" if record[4] is not None else "Running Distance: N/A")
            print(f"Body Fat: {record[5]}%" if record[5] is not None else "Body Fat: N/A")
            print(f"Recorded At: {record[6].strftime('%Y-%m-%d %H:%M')}")
    else:
        print("No health measurements found.")

    
# Input function that shows member health details
def view_member_dashboard(member_id=None):
    print("\n========= Member Dashboard =========")
    member_id = input("Enter Member ID: ")

    if member_id is None:
        member_id = input("Enter Member ID: ")
        
    query = """
        SELECT first_name, last_name, email
        FROM Member
        WHERE member_id = %s;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (member_id,))
            records = cur.fetchone()
    if records:
        print(f"Member: {records[0]} {records[1]}")
        print(f"Email: {records[2]}")
    else:
        print("Error: Member not found.")
        return

    health_query = """
        SELECT
            weight_lbs,
            height_cm,
            heart_rate,
            running_distance_km,
            body_fat_percentage,
            recorded_at
        FROM HealthMetric
        WHERE member_id = %s
        ORDER BY recorded_at DESC, metric_id DESC
        LIMIT 1;
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(health_query, (member_id,))
            latest_health = cur.fetchone()

    # Retrieve the latest weight and running distance from the SQL view
    summary_query = """
        SELECT latest_weight_lbs, latest_running_distance_km
        FROM MemberHealthSummary
        WHERE member_id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(summary_query, (member_id,))
            summary = cur.fetchone()

    # Store the measurements for goal progress calculations
    latest_weight = summary[0] if summary else None
    latest_distance = summary[1] if summary else None
    
    if latest_health:
        print("\n========= Latest Health Metrics =========")
        weight = latest_weight if latest_weight is not None else "N/A"
        running_distance = latest_distance if latest_distance is not None else "N/A"
        height = latest_health[1] if latest_health[1] is not None else "N/A"
        heart_rate = latest_health[2] if latest_health[2] is not None else "N/A"
        body_fat = latest_health[4] if latest_health[4] is not None else "N/A"
        recorded_at = latest_health[5]

        print(f"Weight: {weight} lbs")
        print(f"Height: {height} cm")
        print(f"Heart Rate: {heart_rate} BPM")
        print(f"Running Distance: {running_distance} km")
        print(f"Body Fat: {body_fat}%")
        print(f"Recorded At: {recorded_at}")

    else:
        print("No health measurements recorded.")

    goal_query = """
        SELECT
            goal_type,
            target_value,
            status
        FROM FitnessGoal
        WHERE member_id = %s
        AND status = 'Active';
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(goal_query, (member_id,))
            goals = cur.fetchall()

    print("\n========= Active Fitness Goals =========")
    if goals:
        for goal in goals:
            goal_type = goal[0]
            target_value = goal[1]

            if goal_type == "weight_loss":
                print(f"Target Weight: {target_value} lbs")

                if latest_weight is not None:
                    remaining = max(0, latest_weight - target_value)

                    print(f"Current Weight: {latest_weight} lbs")
                    print(f"Weight Remaining: {remaining:.2f} lbs")
                else:
                    print("Weight progress unavailable.")

            elif goal_type == "running_distance":
                print(f"\nTarget Running Distance: {target_value} km")

                if latest_distance is not None:
                    remaining = max(0, target_value - latest_distance)

                    print(f"Latest Running Distance: {latest_distance} km")
                    print(f"Distance Remaining: {remaining:.2f} km")
                else:
                    print("Running progress unavailable.")

    else:
        print("No active fitness goals found.")


def member_menu():
    while True:
        print("\n========= MEMBER MANAGEMENT =========")
        print("1. Register Member")
        print("2. Update Member Profile")
        print("3. View All Registed Members")
        print("4. Add Fitness Goal")
        print("5. Update Fitness Goal")
        print("6. Add Health Metric")
        print("7. View Health History")
        print("8. View Member Dashboard")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_member()
        elif choice == "2":
            update_member()
        elif choice == "3":
            view_all_members()
        elif choice == "4":
            add_fitness_goal()
        elif choice == "5":
            update_fitness_goal()
        elif choice == "6":
            add_health_metric()
        elif choice == "7":
            view_health_history()
        elif choice == "8":
            view_member_dashboard()
        elif choice == "0":
            print("Exiting Member Management...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    member_menu()