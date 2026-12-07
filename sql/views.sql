-- Create a view that summarizes the latest health metrics for each member
CREATE OR REPLACE VIEW MemberHealthSummary AS
SELECT
    m.member_id,
    m.first_name,
    m.last_name,

    (
        SELECT h.weight_lbs
        FROM HealthMetric h
        WHERE h.member_id = m.member_id
          AND h.weight_lbs IS NOT NULL
        ORDER BY h.recorded_at DESC, h.metric_id DESC
        LIMIT 1
    ) AS latest_weight_lbs,

    (
        SELECT h.running_distance_km
        FROM HealthMetric h
        WHERE h.member_id = m.member_id
          AND h.running_distance_km IS NOT NULL
        ORDER BY h.recorded_at DESC, h.metric_id DESC
        LIMIT 1
    ) AS latest_running_distance_km

FROM Member m;

-- Show the view results
SELECT *
FROM MemberHealthSummary
ORDER BY member_id;


-- Trainer Schedule View
CREATE OR REPLACE VIEW TrainerScheduleView AS
SELECT 
    t.trainer_id,
    'PT Session' AS event_type,
    p.session_date AS event_date,
    p.start_time,
    p.end_time,
    p.status AS event_status
FROM Trainer t
JOIN PTSession p ON t.trainer_id = p.trainer_id

UNION ALL

SELECT 
    t.trainer_id,
    'Class: ' || c.class_name AS event_type,
    c.class_date AS event_date,
    c.start_time,
    c.end_time,
    c.class_status AS event_status
FROM Trainer t
JOIN FitnessClass c ON t.trainer_id = c.trainer_id;

CREATE OR REPLACE VIEW TrainerMemberLookupView AS
WITH LatestMetric AS (
    SELECT DISTINCT ON (member_id) 
        member_id, 
        weight_lbs, 
        running_distance_km, 
        recorded_at
    FROM HealthMetric
    ORDER BY member_id, recorded_at DESC
),
ActiveGoal AS (
    SELECT DISTINCT ON (member_id)
        member_id,
        goal_type,
        target_value
    FROM FitnessGoal
    WHERE status = 'Active'
    ORDER BY member_id, goal_id DESC
)
SELECT 
    m.member_id,
    m.first_name,
    m.last_name,
    m.email,
    ag.goal_type AS active_goal_type,
    ag.target_value AS active_goal_target,
    lm.weight_lbs AS latest_weight,
    lm.running_distance_km AS latest_distance,
    lm.recorded_at AS latest_metric_date
FROM Member m
LEFT JOIN ActiveGoal ag ON m.member_id = ag.member_id
LEFT JOIN LatestMetric lm ON m.member_id = lm.member_id;