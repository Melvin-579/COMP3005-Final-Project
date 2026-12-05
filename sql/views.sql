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