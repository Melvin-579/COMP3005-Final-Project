-- Clean seed data. Run against a fresh database after DDL.sql.
-- Assumes SERIAL IDs start at 1; do not rerun against an already populated database.

-- Members
-- These are members we will be using
INSERT INTO Member (
    first_name,
    last_name,
    email,
    date_of_birth,
    gender,
    phone_number
)
VALUES
    ('John', 'Smith', 'john@hotmail.com', '2001-05-15', 'Male', '6135550101'),
    ('Sarah', 'Johnson', 'sarah@yahoo.com', '1999-08-22', 'Female', '6135550102'),
    ('Michael', 'Brown', 'michael@gmail.com', '2002-03-10', 'Male', '6135550103'),
    ('Damien', 'Lesley', 'Dlesley@gmail.com', '2004-11-22', 'Male', '3438720032'),
    ('Andrew', 'Hawk', 'Ahawk@gmail.com', '1993-06-17', 'Male', '8882987761');


-- Fitness goals
-- fitness goal data for each member
INSERT INTO FitnessGoal (
    member_id,
    goal_type,
    target_value,
    status
)
VALUES 
    (1, 'weight_loss', 200.00, 'Active'), -- member 1 
    (2, 'weight_loss', 185.00, 'Active'), -- member 2
    (3, 'running_distance', 8.00, 'Active'), -- member 3
    (4, 'weight_loss', 300.00, 'Cancelled'), -- member 4
    (5, 'running_distance', 13.00, 'Completed'); -- member 5


-- Historical health metrics
-- health metric data for some members
INSERT INTO HealthMetric (
    member_id,
    weight_lbs,
    recorded_at
)
VALUES
    (1, 245.00, '2026-11-01 09:00:46'), -- member 1's first measurement
    (1, 241.31, '2026-11-14 13:24:22'), -- member 1's second measurement
    (1, 236.10, '2026-12-02 07:00:12'), -- member 1's third measurement
    (2, 163.10, '2026-05-05 11:24:04'), -- member 2's first measurement
    (3, 191.00, '2026-09-27 12:33:09'); -- member 3's first measurement

-- update on member 3
INSERT INTO HealthMetric (
    member_id,
    running_distance_km
)
VALUES (
    3,
    5.50
);


-- Trainers
--Trainer Section
INSERT INTO Trainer (first_name, last_name, email, phone_number, specialization, hire_date) VALUES
('Paul', 'Harry', 'paul.harry@fitnessclub.com', '613-555-0101', 'Strength Training', '2021-03-15'), 
('Sarah', 'Hay', 'sarah.hay@fitnessclub.com', '613-555-0102', 'Cardio', '2022-06-01'),
('Mike', 'Tyson', 'mike.tyson@fitnessclub.com', '613-555-0103', 'Boxing', '2023-01-10');


-- Trainer availability
INSERT INTO TrainerAvailability (trainer_id, available_date, start_time, end_time) VALUES
(1, '2026-12-10', '09:00', '12:00'),
(1, '2026-12-12', '14:00', '17:00'),
(2, '2026-12-11', '08:00', '11:00'),
(2, '2026-12-13', '15:00', '18:00'),
(3, '2026-12-14', '10:00', '13:00');



------------------------- Admin Seed Data ----------------------------------
-- Rooms
INSERT INTO Room (room_number, room_type, capacity) VALUES
    ('101', 'Studio', 30),
    ('102', 'Weight Room', 20),
    ('103', 'Training Room', 5);

-- Equipment
INSERT INTO Equipment (equipment_name, serial_number, room_id, equipment_status, last_serviced) VALUES
    ('Treadmill', 'T-0001', 1, 'Operational', '2026-10-02'),
    ('Rowing Machine', 'RM-0001', 2, 'Operational', '2026-09-18'),
    ('Cable Machine', 'CM-0001', 1, 'Under Repair', '2026-04-11'),
    ('Spin Bike', 'SB-0001', NULL, 'Out of Order', NULL);


-- Fitness classes
INSERT INTO FitnessClass (class_name, trainer_id, room_id, class_date, start_time, end_time, class_capacity, class_status) VALUES
    ('Morning Yoga', 1, 1, '2026-12-10', '07:00', '08:00', 20, 'Scheduled'),
    ('Strength Basics', 1, 2, '2026-12-10', '18:00', '19:00', 12, 'Scheduled'),
    ('Pilates', 1, 3, '2026-12-11', '12:00', '13:00',  5, 'Cancelled');


-- Class enrollments
INSERT INTO ClassEnrollment (member_id, class_id, enrollment_date, status, attended) VALUES
(1, 1, '2026-12-01', 'Enrolled', FALSE),
(2, 2, '2026-12-02', 'Enrolled', FALSE),
(3, 3, '2026-12-03', 'Enrolled', FALSE);


-- Equipment maintenance
INSERT INTO MaintenanceRecord (equipment_id, issue_description, logged_at, maintenance_status, resolved_at, maintenance_notes) VALUES
    (3, 'Cable tension slipping on the left pulley', '2026-11-20 09:15', 'Open', NULL, NULL),
    (1, 'Belt replacement and calibration', '2026-10-02 14:00', 'Resolved', '2026-10-02 16:30', 'Belt replaced under warranty'),
    (2, 'Resistance band fraying on the rowing handle', '2026-11-28 08:40', 'In Progress', NULL, NULL);


-- Invoices
INSERT INTO Invoice (member_id, due_date) VALUES
    (1, '2026-12-31'),
    (2, '2026-12-31'),
    (3, '2027-01-15');


-- Invoice line items
INSERT INTO InvoiceLineItem (invoice_id, line_no, description, amount) VALUES
    (1, 1, 'Monthly membership - December', 60.00),
    (1, 2, 'Personal training session',     45.00),
    (2, 1, 'Monthly membership - December', 60.00),
    (3, 1, 'Group class enrollment - December', 30.00);


-- Payments
INSERT INTO Payment (invoice_id, amount, payment_method, status, paid_at) VALUES
    (1, 50.00, 'Credit Card', 'Completed', '2026-12-03 10:20'),
    (1, 25.00, 'Cash', 'Completed', '2026-12-04 09:05'),
    (2, 60.00, 'Debit Card', 'Completed', '2026-12-03 15:40');


-- PTSession
INSERT INTO PTSession (
    member_id,
    trainer_id,
    availability_date,
    room_id,
    start_time,
    end_time,
    status
)
VALUES
    (1, 1, '2026-12-15', 1, '10:00:00', '11:00:00', 'Scheduled'),
    (2, 2, '2026-12-16', 2, '12:00:00', '13:00:00', 'Scheduled'),
    (3, 3, '2026-12-17', 3, '14:00:00', '15:00:00', 'Scheduled'),
    (1, 2, '2026-12-18', 1, '09:00:00', '10:00:00', 'Scheduled'),
    (2, 1, '2026-12-19', 2, '11:00:00', '12:00:00', 'Cancelled');

