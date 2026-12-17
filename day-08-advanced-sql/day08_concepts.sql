SELECT * FROM accounts ORDER BY id; -- 9000, 6000

-- ROLLBACK: discard an uncommitted change.
BEGIN;
UPDATE accounts SET balance = balance - 2000 WHERE id = 1;
SELECT * FROM accounts ORDER BY id; -- 7000, 6000 within transaction
ROLLBACK;
SELECT * FROM accounts ORDER BY id; -- 9000, 6000

-- SAVEPOINT: undo only operations after the checkpoint.
BEGIN;
UPDATE accounts SET balance = balance + 500 WHERE id = 1;
SAVEPOINT sp1;
UPDATE accounts SET balance = balance + 1500 WHERE id = 2;
ROLLBACK TO SAVEPOINT sp1;
RELEASE SAVEPOINT sp1;
COMMIT;
SELECT * FROM accounts ORDER BY id; -- 9500, 6000

-- Failed transaction demonstration: run these commented commands
-- interactively in psql, NOT as part of this ON_ERROR_STOP script.
-- BEGIN;
-- UPDATE accounts SET balance = balance + 1000 WHERE id = 1;
-- UPDATE accounts SET balance = balance - 20000 WHERE id = 2;
-- The second update violates CHECK (balance >= 0).
-- ROLLBACK;
-- SELECT * FROM accounts ORDER BY id; -- 9500, 6000

-- 5. ISOLATION AND ACID
SHOW transaction_isolation;

BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;
SELECT * FROM accounts ORDER BY id;
COMMIT;

-- Atomicity: all or nothing.
-- Consistency: preserves constraints and application invariants.
-- Isolation: controls interactions between concurrent transactions.
-- Durability: committed changes survive failures with durable settings.
-- Production transfers also need validated account IDs, amounts,
-- sufficient funds, correct concurrency handling, and error handling.
