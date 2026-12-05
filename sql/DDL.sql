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


