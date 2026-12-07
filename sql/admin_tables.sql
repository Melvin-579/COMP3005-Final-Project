-- Rooms table
CREATE TABLE Room (
       room_id SERIAL PRIMARY KEY,
       room_number VARCHAR(10) NOT NULL UNIQUE,
       room_type VARCHAR(30) NOT NULL,
       capacity INTEGER NOT NULL CHECK (capacity > 0)
);

CREATE TABLE Equipment (
       equipment_id SERIAL PRIMARY KEY,
       equipment_name VARCHAR(50) NOT NULL, serial_number VARCHAR(50) NOT NULL UNIQUE, room_id INTEGER REFERENCES Room(room_id), equipment_status VARCHAR(20) NOT NULL DEFAULT 'Operational'
            CHECK(equipment_status IN ('Operational', 'Under Repair', 'Out of Order')),
       last_serviced DATE
);

CREATE TABLE FitnessClass (
       class_id SERIAL PRIMARY KEY,
       class_name VARCHAR(50) NOT NULL,
       trainer_id INTEGER NOT NULL REFERENCES Trainer(trainer_id),
       room_id INTEGER NOT NULL REFERENCES Room(room_id),
       class_date DATE NOT NULL,
       start_time TIME NOT NULL,
       end_time TIME NOT NULL,
       class_capacity INTEGER NOT NULL CHECK (class_capacity > 0),
       class_status VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
            CHECK (class_status IN ('Scheduled', 'Cancelled', 'Completed')),
       CONSTRAINT class_times CHECK (end_time > start_time)
);

CREATE TABLE MaintenanceRecord (
       maintenance_id SERIAL PRIMARY KEY,
       equipment_id INTEGER NOT NULL REFERENCES Equipment(equipment_id) ON DELETE CASCADE,
       issue_description TEXT NOT NULL,
       logged_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       maintenance_status VARCHAR(20) NOT NULL DEFAULT 'Open'
            CHECK (maintenance_status IN ('Open','In Progress','Resolved')),
       resolved_at TIMESTAMP,
       maintenance_notes TEXT,
       CONSTRAINT resolved_after_logged
            CHECK (resolved_at IS NULL OR resolved_at > logged_at),
       CONSTRAINT resolved_iff_resolve_at
            CHECK ((maintenance_status = 'Resolved') = (resolved_at IS NOT NULL))
);

CREATE TABLE Invoice (
       invoice_id SERIAL PRIMARY KEY,
       member_id INTEGER NOT NULL REFERENCES Member(member_id),
       issued_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       due_date DATE NOT NULL,
       invoice_status VARCHAR(20) NOT NULL DEFAULT 'Unpaid'
            CHECK(invoice_status IN ('Unpaid','Partially Paid','Paid','Overdue','Cancelled'))
);

CREATE TABLE InvoiceLineItem (
       invoice_id INTEGER NOT NULL REFERENCES Invoice(invoice_id) ON DELETE CASCADE,
       line_no INTEGER NOT NULL,
       description VARCHAR(100) NOT NULL,
       amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0),
       PRIMARY KEY (invoice_id, line_no)
);

CREATE TABLE Payment (
       payment_id SERIAL PRIMARY KEY,
       invoice_id INTEGER NOT NULL REFERENCES Invoice(invoice_id) ON DELETE CASCADE,
       amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0),
       payment_method VARCHAR(20) NOT NULL
            CHECK(payment_method IN ('Cash','Credit Card','Debit Card','Bank Transfer')),
       status VARCHAR(20) NOT NULL DEFAULT 'Completed'
            CHECK (status IN ('Pending', 'Completed', 'Failed', 'Refunded')),
       created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
       paid_at TIMESTAMP
);
