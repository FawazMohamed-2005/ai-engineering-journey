-- Day 9: Employee Management System
-- Database: employee_db

CREATE TABLE IF NOT EXISTS employees (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    salary NUMERIC(10,2) NOT NULL CHECK (salary > 0),
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- Optional sample data
INSERT INTO employees (name, email, department, salary)
VALUES
    ('Arun', 'arun@example.com', 'Engineering', 55000),
    ('Priya', 'priya@example.com', 'HR', 45000),
    ('Rahul', 'rahul@example.com', 'Engineering', 65000)
ON CONFLICT (email) DO NOTHING;

Two new syntax points
- IF NOT EXISTS — Avoids an error if the table already exists.
- ON CONFLICT (email) DO NOTHING — Skips inserting a record if its email already exists.
To execute the file
psql -U postgres -d employee_db -f schema.sql