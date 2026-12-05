
-- JOIN table operation
SELECT
    m.first_name,
    m.last_name,
    f.goal_type,
    f.target_value,
    f.status
FROM Member m
JOIN FitnessGoal f
    ON m.member_id = f.member_id
WHERE f.status = 'Active'; -- this lines only shows members with active status


SELECT
    weight_lbs,
    recorded_at
FROM HealthMetric
WHERE member_id = 1
ORDER BY recorded_at DESC
LIMIT 1;
