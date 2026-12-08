# COMP 3005 Final Project — Health and Fitness Club Management System

## Group Members
**Melvin Nwabuisi (101304547) - Project Lead**
- Created github repository and delegated tasks to each group member by creating branches.
- Implemented database setup, main.py and member.py functions, as well the DDL and DML queries related to them.
- Designed Relational Schema

**Paul Harry Thuema (student id)**
- Implemented trainer.py functions with DDL, DML and indexes queries for them.
- Designed ER Diagram

**Jose Rodriguez (student id)**
- Implemented admin.py functions with DDL. DML and trigger queries for them.
- Made Normalization document

## Project Description

This project implements a Health and Fitness Club Management System using PostgreSQL and Python.

The application connects to a PostgreSQL database and allows members, trainers, and administrative staff to manage club information through a terminal-based menu.

## Technologies Used

- PostgreSQL
- pgAdmin 4
- Python
- psycopg (PostgreSQL client)
- python-dotenv

## Project Structure

```text
COMP3005-Final-Project/
├── app/
│   ├── admin.py
│   ├── db.py
│   ├── main.py
│   ├── member.py
│   ├── trainer.py
│   └── test_connection.py
├── docs/
│   └── ERD.pdf
├── sql/
│   ├── DDL.sql
│   ├── DML.sql
│   ├── indexes.sql
│   ├── triggers.sql
│   └── views.sql
├── .env.example
└── README.md
```

## Database Setup

1. Install PostgreSQL and pgAdmin 4.
2. Open pgAdmin 4 and connect to your PostgreSQL server.
3. Create a database named `fitness_club`.
4. Open the Query Tool for `fitness_club`.
5. Execute `sql/DDL.sql` to create the tables.
6. Execute `sql/triggers.sql` to create the trigger functions and triggers.
7. Execute `sql/DML.sql` to insert the sample data.
8. Execute `sql/views.sql` and `sql/indexes.sql`.

Run the scripts on a new, empty database to avoid duplicate sample records.

## Application Setup

**1. Install Python**

Ensure that Python 3 and pip are installed.

**2. Install dependencies**

Open a terminal in the **project root directory** and execute:

```bash
python -m pip install "psycopg[binary]" python-dotenv
```

**3. Configure the PostgreSQL connection**

Create a `.env` file in the project root with your local PostgreSQL connection information:

```env
DB_NAME=fitness_club
DB_USER=postgres
DB_PASSWORD=YOUR_POSTGRES_PASSWORD
DB_HOST=localhost
DB_PORT=5432
```

Replace `YOUR_POSTGRES_PASSWORD` with your local PostgreSQL password. The `app/db.py` file reads these values. Do not submit your real `.env` file.

**4. Run the application**

From the project root directory, execute:

```bash
python app/main.py
```

## Application Functions

### Member Management (`member.py`)

Members can register, update their profiles and fitness goals, record health metrics, view health history, and view their dashboard.

### Trainer Management (`trainer.py`)

Trainers can register, update their details, add availability, view schedules, look up member information, enroll members in classes, and record attendance.

### Administration (`admin.py`)

Administrative staff can assign rooms, create fitness classes, log and resolve equipment maintenance, generate invoices, add invoice line items, view invoices, and record simulated payments.

## Testing the Application

Run `python app/main.py` and select a menu option to test each role. Use existing IDs from the sample data in `sql/DML.sql`.

Test both successful operations and invalid inputs, such as duplicate member emails, overlapping reservations, nonexistent IDs, and invalid payment amounts.

You can verify database changes in the pgAdmin Query Tool. For example:

```sql
SELECT * FROM Member;
SELECT * FROM PTSession;
SELECT * FROM Invoice;
SELECT * FROM Payment;
```

## Demonstration Video

[Add demonstration video URL here]
