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

--Putting this here right now just for testing, will need it to be removes
INSERT INTO Trainer (first_name, last_name, email, phone_number, specialization, hire_date) VALUES
       ('Nadia', 'Reyes', 'n.reyes@fitclub.example', '6135552222', 'Yoga', '2023-03-06');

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
    (2, 'Resistance band fraying on the rowing handle', '2026-11-28 08:40', 'In Progress');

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
