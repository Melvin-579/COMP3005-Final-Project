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

