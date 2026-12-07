CREATE TABLE Trainer (
    trainer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone_number VARCHAR(20) NOT NULL,
    specialization VARCHAR(50) NOT NULL,
    hire_date DATE NOT NULL
);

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