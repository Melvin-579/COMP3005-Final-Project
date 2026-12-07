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

-- test email duplication
INSERT INTO Member (
    first_name,
    last_name,
    email,
    date_of_birth,
    gender,
    phone_number
)
VALUES (
    'James',
    'Wilson',
    'john@hotmail.com',
    '2000-08-15',
    'Male',
    '6135550199'
);

---------------------- FitnessGoal Table tests --------------------------------------
-- test invalid goal_type
INSERT INTO FitnessGoal (
    member_id, goal_type, target_value, status
)
VALUES (
    1, 'swimming', 10.00, 'Active'
);

-- test negative target_value
INSERT INTO FitnessGoal (
    member_id, goal_type, target_value, status
)
VALUES (
    1, 'weight_loss', -20.00, 'Active'
);

-- test invalid member id
INSERT INTO FitnessGoal (
    member_id, goal_type, target_value, status
)
VALUES (
    99999, 'weight_loss', 200.00, 'Active'
);

------------------------- HealthMetric Table tests ----------------------------------
-- test negative weight
INSERT INTO HealthMetric (member_id, weight_lbs)
VALUES (1, -150.00);

-- test invalid body fat percentage
INSERT INTO HealthMetric (member_id, body_fat_percentage)
VALUES (1, 120.00);

-- test empty health measurement
INSERT INTO HealthMetric (member_id)
VALUES (1);





------------------------- Admin Seed Data ----------------------------------
INSERT INTO Room (room_number, room_type, capacity) VALUES
    ('101', 'Studio', 30),
    ('102', 'Weight Room', 20),
    ('103', 'Training Room', 5);

INSERT INTO Equipment (equipment_name, serial_number, room_id, equipment_status, last_serviced) VALUES
    ('Treadmill', 'T-0001', 1, 'Operational', '2026-10-02'),
    ('Rowing Machine', 'RM-0001', 2, 'Operational', '2026-09-18'),
    ('Cable Machine', 'CM-0001', 1, 'Under Repair', '2026-04-11'),
    ('Spin Bike', 'SB-0001', NULL, 'Out of Order', NULL);

INSERT INTO FitnessClass (class_name, trainer_id, room_id, class_date, start_time, end_time, class_capacity, class_status) VALUES
    ('Morning Yoga', 1, 1, '2026-12-10', '07:00', '08:00', 20, 'Scheduled'),
    ('Strength Basics', 1, 2, '2026-12-10', '18:00', '19:00', 12, 'Scheduled'),
    ('Pilates', 1, 3, '2026-12-11', '12:00', '13:00',  5, 'Cancelled');

INSERT INTO MaintenanceRecord (equipment_id, issue_description, logged_at, maintenance_status, resolved_at, maintenance_notes) VALUES
    (3, 'Cable tension slipping on the left pulley', '2026-11-20 09:15', 'Open', NULL, NULL),
    (1, 'Belt replacement and calibration', '2026-10-02 14:00', 'Resolved', '2026-10-02 16:30', 'Belt replaced under warranty'),
    (2, 'Resistance band fraying on the rowing handle', '2026-11-28 08:40', 'In Progress', NULL, NULL);

INSERT INTO Invoice (member_id, due_date) VALUES
    (1, '2026-12-31'),
    (2, '2026-12-31'),
    (3, '2027-01-15');

INSERT INTO InvoiceLineItem (invoice_id, line_no, description, amount) VALUES
    (1, 1, 'Monthly membership - December', 60.00),
    (1, 2, 'Personal training session',     45.00),
    (2, 1, 'Monthly membership - December', 60.00),
    (3, 1, 'Group class enrollment - December', 30.00);

INSERT INTO Payment (invoice_id, amount, payment_method, status, paid_at) VALUES
    (1, 50.00, 'Credit Card', 'Completed', '2026-12-03 10:20'),
    (1, 25.00, 'Cash', 'Completed', '2026-12-04 09:05'),
    (2, 60.00, 'Debit Card', 'Completed', '2026-12-03 15:40');

--Trainer Section
INSERT INTO Trainer (first_name, last_name, email, phone_number, specialization, hire_date) VALUES
('Paul', 'Harry', 'paul.harry@fitnessclub.com', '613-555-0101', 'Strength Training', '2021-03-15'), 
('Sarah', 'Hay', 'sarah.hay@fitnessclub.com', '613-555-0102', 'Cardio', '2022-06-01'),
('Mike', 'Tyson', 'mike.tyson@fitnessclub.com', '613-555-0103', 'Boxing', '2023-01-10')
--ON CONFLICT (email) DO NOTHING;

INSERT INTO TrainerAvailability (trainer_id, available_date, start_time, end_time) VALUES
(1, '2026-12-10', '09:00', '12:00'),
(1, '2026-12-12', '14:00', '17:00'),
(2, '2026-12-11', '08:00', '11:00'),
(2, '2026-12-13', '15:00', '18:00'),
(3, '2026-12-14', '10:00', '13:00')
--ON CONFLICT DO NOTHING;

INSERT INTO ClassEnrollment (member_id, class_id, enrollment_date, status, attended) VALUES
(1, 1, '2026-12-01', 'Enrolled', FALSE),
(2, 2, '2026-12-02', 'Enrolled', FALSE),
(3, 3, '2026-12-03', 'Enrolled', FALSE)
--ON CONFLICT (member_id, class_id) DO NOTHING;

--Update trainer's specialization
UPDATE trainer
SET specialization = 'Strenght & Conditioning'
WHERE trainer_id = 1;

--Update completion status of PT session
UPDATE PTSession 
SET status = 'Completed' 
WHERE session_id = 1;

--Update class attendance
UPDATE ClassEnrollment 
SET attended = TRUE, status = 'Completed' 
WHERE enrollment_id = 1;

--Tests

--Test the view
--Test for the trainer member lookup
SELECT 
    t.first_name || ' ' || t.last_name AS trainer_name,
    v.event_type,
    v.event_date,
    v.start_time,
    v.end_time,
    v.event_status
FROM TrainerScheduleView v
JOIN Trainer t ON v.trainer_id = t.trainer_id
ORDER BY v.event_date, v.start_time;

--Test for the member lookup; should show member 1 john smith and his details
SELECT 
    member_id, 
    first_name, 
    last_name, 
    active_goal_type, 
    active_goal_target, 
    latest_weight, 
    latest_metric_date
FROM TrainerMemberLookupView
WHERE first_name ILIKE '%John%' OR last_name ILIKE '%John%';

--Test dor the overlap in the availability for trainers
SELECT availability_id, start_time, end_time
FROM TrainerAvailability
WHERE trainer_id = 1 
  AND available_date = '2026-12-10'
  AND (start_time, end_time) OVERLAPS ('10:00'::time, '13:00'::time);

--Test for the enrollment for a trainer class
SELECT 
    m.first_name, 
    m.last_name, 
    c.class_name, 
    e.status, 
    e.attended
FROM ClassEnrollment e
JOIN Member m ON e.member_id = m.member_id
JOIN FitnessClass c ON e.class_id = c.class_id
WHERE c.trainer_id = 1; 

--Double booking test; Should fail this is to show that booking a PT session that has already been booked wont work
-- Test: Attempting to double-book a trainer's availability slot
INSERT INTO PTSession (
    member_id, 
    trainer_id, 
    availability_id, 
    room_id, 
    start_time, 
    end_time, 
    status
) 
VALUES (
    2,          -- Sarah Hay
    1,          -- Paul Harry
    1,          -- Availability ID 1 (ALREADY USED)
    2,          -- Room 2
    '09:00', 
    '10:00', 
    'Scheduled'
);

--Scheduling end time before start time; should fail cause the end time has to be after the start time
-- Test: Attempting to insert a PT Session where end_time is before start_time
INSERT INTO PTSession (
    member_id, 
    trainer_id, 
    availability_id, 
    room_id, 
    start_time, 
    end_time, 
    status
) 
VALUES (
    2, 
    1, 
    2,          -- Availability ID 2 is unused, so it won't fail on the unique constraint
    2, 
    '14:00',    -- Start time
    '13:00',    -- End time (INVALID)
    'Scheduled'
);
