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