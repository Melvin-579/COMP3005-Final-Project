-- Member Table
CREATE TABLE Member (
    member_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(20) NOT NULL,
    phone_number VARCHAR(20) NOT NULL
);

-- FitnessGoal Table
CREATE TABLE FitnessGoal (
    goal_id SERIAL PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES Member(member_id),
    goal_type VARCHAR(30) NOT NULL
        CHECK (goal_type IN ('weight_loss', 'running_distance')),
    target_value DECIMAL(6,2) NOT NULL
        CHECK (target_value > 0),
    status VARCHAR(20) NOT NULL
        CHECK(status IN ('Active', 'Completed', 'Cancelled'))
);

-- HealthMetric Table
CREATE TABLE HealthMetric (
    metric_id SERIAL PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES Member(member_id),
    weight_lbs DECIMAL(6,2)
        CHECK(weight_lbs > 0),
    height_cm DECIMAL(5,2)
        CHECK(height_cm > 0),
    heart_rate INTEGER
        CHECK(heart_rate > 0),
    running_distance_km DECIMAL(6,2)
        CHECK(running_distance_km >= 0),
    body_fat_percentage DECIMAL(5,2)
        CHECK(body_fat_percentage BETWEEN 0 AND 100),
    recorded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK(
        weight_lbs IS NOT NULL OR
        height_cm IS NOT NULL OR
        heart_rate IS NOT NULL OR
        running_distance_km IS NOT NULL OR
        body_fat_percentage IS NOT NULL
    )
);

-- Create trainer table
CREATE TABLE Trainer (
    trainer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(20) NOT NULL,
    specialization VARCHAR(50) NOT NULL,
    hire_date DATE NOT NULL
);

-- Rooms table
CREATE TABLE Room (
       room_id SERIAL PRIMARY KEY,
       room_number VARCHAR(10) NOT NULL UNIQUE,
       room_type VARCHAR(30) NOT NULL,
       capacity INTEGER NOT NULL CHECK (capacity > 0)
);

-- Personal training sessions
CREATE TABLE PTSession (
    session_id SERIAL PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES Member(member_id),
    trainer_id INTEGER NOT NULL REFERENCES Trainer(trainer_id),
    availability_date DATE NOT NULL,
    room_id INTEGER NOT NULL REFERENCES Room(room_id),
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
        CHECK (status IN ('Scheduled', 'Completed', 'Cancelled')),
    CONSTRAINT ptsession_valid_time
        CHECK (end_time > start_time)
);

-- Create FitnessClass table
CREATE TABLE FitnessClass (
       class_id SERIAL PRIMARY KEY,
       class_name VARCHAR(50) NOT NULL,
       trainer_id INTEGER NOT NULL REFERENCES Trainer(trainer_id),
       room_id INTEGER NOT NULL REFERENCES Room(room_id),
       class_date DATE NOT NULL,
       start_time TIME NOT NULL,
       end_time TIME NOT NULL,
       class_capacity INTEGER NOT NULL CHECK (class_capacity > 0),
       class_status VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
            CHECK (class_status IN ('Scheduled', 'Cancelled', 'Completed')),
       CONSTRAINT class_times CHECK (end_time > start_time)
);

-- Requires fitnessClass table to exist
CREATE TABLE IF NOT EXISTS TrainerAvailability (
    availability_id SERIAL PRIMARY KEY,
    trainer_id INTEGER NOT NULL REFERENCES Trainer(trainer_id),
    available_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    is_booked BOOLEAN DEFAULT FALSE,
    CONSTRAINT check_times CHECK (end_time > start_time)
);

--Requires fitnessClass table to exist
CREATE TABLE IF NOT EXISTS ClassEnrollment (
    enrollment_id SERIAL PRIMARY KEY,
    member_id INTEGER NOT NULL REFERENCES Member(member_id),
    class_id INTEGER NOT NULL REFERENCES FitnessClass(class_id),
    enrollment_date DATE NOT NULL,
    status VARCHAR(20) NOT NULL CHECK (status IN ('Enrolled', 'Completed', 'Canceled')),
    attended BOOLEAN DEFAULT FALSE,
    UNIQUE(member_id, class_id)
);


-- Create Equipment table
CREATE TABLE Equipment (
       equipment_id SERIAL PRIMARY KEY,
       equipment_name VARCHAR(50) NOT NULL, serial_number VARCHAR(50) NOT NULL UNIQUE, room_id INTEGER REFERENCES Room(room_id), equipment_status VARCHAR(20) NOT NULL DEFAULT 'Operational'
            CHECK(equipment_status IN ('Operational', 'Under Repair', 'Out of Order')),
       last_serviced DATE
);


-- Create MaintenanceRecord table
CREATE TABLE MaintenanceRecord (
       maintenance_id SERIAL PRIMARY KEY,
       equipment_id INTEGER NOT NULL REFERENCES Equipment(equipment_id) ON DELETE CASCADE,
       issue_description TEXT NOT NULL,
       logged_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       maintenance_status VARCHAR(20) NOT NULL DEFAULT 'Open'
            CHECK (maintenance_status IN ('Open','In Progress','Resolved')),
       resolved_at TIMESTAMP,
       maintenance_notes TEXT,
       CONSTRAINT resolved_after_logged
            CHECK (resolved_at IS NULL OR resolved_at > logged_at),
       CONSTRAINT resolved_iff_resolve_at
            CHECK ((maintenance_status = 'Resolved') = (resolved_at IS NOT NULL))
);

-- Create Invoice table
CREATE TABLE Invoice (
       invoice_id SERIAL PRIMARY KEY,
       member_id INTEGER NOT NULL REFERENCES Member(member_id),
       issued_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       due_date DATE NOT NULL,
       invoice_status VARCHAR(20) NOT NULL DEFAULT 'Unpaid'
            CHECK(invoice_status IN ('Unpaid','Partially Paid','Paid','Overdue','Cancelled'))
);

-- Create InvoiceLineItem table
CREATE TABLE InvoiceLineItem (
       invoice_id INTEGER NOT NULL REFERENCES Invoice(invoice_id) ON DELETE CASCADE,
       line_no INTEGER NOT NULL,
       description VARCHAR(100) NOT NULL,
       amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0),
       PRIMARY KEY (invoice_id, line_no)
);

-- Create Payment table
CREATE TABLE Payment (
       payment_id SERIAL PRIMARY KEY,
       invoice_id INTEGER NOT NULL REFERENCES Invoice(invoice_id) ON DELETE CASCADE,
       amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0),
       payment_method VARCHAR(20) NOT NULL
            CHECK(payment_method IN ('Cash','Credit Card','Debit Card','Bank Transfer')),
       status VARCHAR(20) NOT NULL DEFAULT 'Completed'
            CHECK (status IN ('Pending', 'Completed', 'Failed', 'Refunded')),
       created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       paid_at TIMESTAMP
);
