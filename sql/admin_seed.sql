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
