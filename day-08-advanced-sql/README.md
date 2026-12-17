# Day 08 — Advanced SQL and Database Design

Part of my 30-day AI Engineering Journey. This concludes the dedicated SQL foundation phase and prepares me for Python/PostgreSQL backend development.

## Learning outcomes

- Design normalized relational tables using 1NF, 2NF and 3NF.
- Create and select appropriate indexes.
- Read query plans and compare execution performance.
- Manage transactions using COMMIT, ROLLBACK and SAVEPOINT.
- Understand ACID and transaction isolation.

## Running the practice

The accompanying SQL script is standalone and uses fictional data. Run it once in a fresh database so it does not conflict with existing practice tables.

From PowerShell, with psql on PATH and the current directory containing the SQL file:

```powershell
psql -U postgres -d postgres -c "CREATE DATABASE day08_practice;"
psql -U postgres -d day08_practice -v ON_ERROR_STOP=1 -f day08_concepts.sql
```

To enter psql: `psql -U postgres -d day08_practice`.

Useful psql commands:

| Command | Purpose |
|---|---|
| `\c day08_practice` | Switch database |
| `\dt` | List tables |
| `\d employees` | Describe table and indexes |
| `\di` | List indexes |
| `\r` | Clear unfinished SQL input |
| `\q` | Exit psql |

A prompt ending in `=#` (or `=>` for a non-superuser) is ready for input. A prompt ending in `-#` or `(#` indicates unfinished input or unmatched parentheses. Use Ctrl+C or `\r` to reset ordinary unfinished input. Commands ending in semicolons execute the current SQL statement.

## 1. Database normalization

Normalization organizes data to reduce redundancy and prevent anomalies:

- **Insertion anomaly:** cannot add a department until an employee exists.
- **Update anomaly:** changing a department name requires updating many duplicate rows.
- **Deletion anomaly:** deleting the last employee also loses department details.

### Normal forms

| Normal form | Main requirement |
|---|---|
| 1NF | Atomic values; no repeating groups |
| 2NF | 1NF and no partial dependency of non-key attributes on a candidate key |
| 3NF | 2NF and no problematic transitive dependency of non-key attributes on a key |

A functional dependency means one attribute or attribute set determines another, e.g. customer_id → customer_name.

### Practice: e-commerce schema

Original relation:

| order_id | customer_id | customer_name | product_id | product_name | quantity |
|---|---|---|---|---|---|
| 1 | 101 | Arun | 201 | Laptop | 2 |
| 1 | 101 | Arun | 202 | Mouse | 1 |
| 2 | 102 | Priya | 201 | Laptop | 1 |

The original order-line key is (order_id, product_id). Customer and product details should not be duplicated, and quantity belongs to the order line because different orders can contain different quantities of the same product.

Normalized schema:

| Table | Columns and keys |
|---|---|
| customers | customer_id (PK), customer_name |
| products | product_id (PK), product_name |
| orders | order_id (PK), customer_id (FK) |
| order_items | order_id (FK), product_id (FK), quantity; composite PK (order_id, product_id) |

Relationships: customers 1:N orders; orders 1:N order_items; products 1:N order_items. Order items resolve the many-to-many relationship between orders and products.

```sql
CREATE TABLE order_items (
    order_id INTEGER REFERENCES orders(order_id),
    product_id INTEGER REFERENCES products(product_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);
```

Use case: storing order history, product catalogs, customers and line items without duplication. Joins reconstruct the report.

## 2. Indexes

An index is an additional data structure that helps the database find relevant rows without scanning the entire table. A B-tree lookup generally has logarithmic search cost in the index, but returning many rows also incurs additional work.

### Types by column or condition

```sql
-- Single-column
CREATE INDEX idx_salary ON employees(salary);

-- Composite
CREATE INDEX idx_dept_salary ON employees(department_id, salary);

-- Unique
CREATE UNIQUE INDEX idx_employee_email ON employees(email);

-- Partial
CREATE INDEX idx_act ON employees(salary) WHERE is_active = TRUE;
```

| Index | Use case |
|---|---|
| Single-column | Frequent filtering/sorting on one column |
| Composite | Common filters on department and salary; leading column order matters |
| Unique | Enforce uniqueness for indexed values |
| Partial | Index a commonly queried subset of rows |

Primary key and UNIQUE constraints already create unique indexes in PostgreSQL. Avoid redundant indexes. PostgreSQL's ordinary unique indexes allow multiple NULLs unless configured otherwise. Foreign keys do not automatically create an index on the referencing column; add one if workloads justify it.

A composite B-tree on (department_id, salary) is particularly useful for equality on department_id and a range on salary. It is not generally a substitute for an index optimized for salary-only queries.

### PostgreSQL index access methods

| Method | Common use |
|---|---|
| B-tree (default) | Equality, ranges, ordering |
| Hash | Equality |
| GIN | JSONB, arrays, full-text search |
| GiST | Spatial data, ranges and specialized operators |
| BRIN | Very large tables with values correlated with physical row order |
| SP-GiST | Specialized partitioned search structures |

```sql
-- Specify an access method
CREATE INDEX idx_example ON employees USING btree (name);

-- List indexes
SELECT indexname, indexdef
FROM pg_indexes
WHERE schemaname = 'public' AND tablename = 'employees';

-- Remove an index
DROP INDEX idx_example;
```

Trade-off: indexes can speed up reads but consume storage and require maintenance on writes. Create them based on actual query patterns.

## 3. Query optimization

### ANALYZE, EXPLAIN and EXPLAIN ANALYZE

```sql
ANALYZE performance_test;

EXPLAIN
SELECT * FROM performance_test WHERE salary = 75000;

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM performance_test WHERE salary = 75000;
```

| Command | Meaning |
|---|---|
| ANALYZE | Collects table statistics for the query planner |
| EXPLAIN | Shows estimated execution plan without executing the statement |
| EXPLAIN ANALYZE | Executes the statement and reports estimates and actual performance |
| BUFFERS | Adds buffer-access information to the plan |

Important: EXPLAIN ANALYZE also executes data-modifying queries. Use a test database or an appropriate rollback strategy; some effects, such as sequence advances, are not rolled back.

### Reading plans

| Field | Meaning |
|---|---|
| cost | Estimated startup and total cost in planner units, not milliseconds |
| rows | Number of rows estimated or actually produced by a plan node |
| width | Estimated average row size (bytes) |
| actual time | Actual startup and total time at a node in milliseconds (averaged per loop) |
| loops | Number of node executions |
| Filter | Condition applied after retrieving rows |
| Index Cond | Condition used by the index |
| Planning Time | Time to plan |
| Execution Time | Total execution time |

### Scan types

- Seq Scan: reads the table sequentially.
- Index Scan: finds relevant rows using an index and retrieves table rows as needed.
- Index Only Scan: obtains needed values from the index, sometimes still checking heap visibility.
- Bitmap Index/Heap Scan: identifies matching row locations and retrieves heap pages efficiently.

### Performance experiment

```sql
CREATE TABLE performance_test (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    salary INTEGER NOT NULL
);
INSERT INTO performance_test(salary)
SELECT generate_series(1, 100000) + 20000;

ANALYZE performance_test;

-- Before
EXPLAIN ANALYZE
SELECT * FROM performance_test WHERE salary = 75000;

CREATE INDEX idx_test_salary ON performance_test(salary);

-- After
EXPLAIN ANALYZE
SELECT * FROM performance_test WHERE salary = 75000;
```

Expected: often a sequential scan before and an index scan afterward, with substantially faster execution for this selective query. I observed a faster execution after indexing in my practice. Exact timings were not recorded.

An index is not always faster: small tables, broad filters, stale statistics, or expensive random access can favor a sequential scan. Compare actual plans and repeat measurements because caches and hardware affect timing.

## 4. Transactions

A transaction is a logical unit of database work that commits together or can be undone.

| Command | Purpose |
|---|---|
| BEGIN | Start transaction |
| COMMIT | Commit changes |
| ROLLBACK | Cancel uncommitted changes |
| SAVEPOINT sp1 | Set a checkpoint |
| ROLLBACK TO SAVEPOINT sp1 | Undo changes after a checkpoint |
| RELEASE SAVEPOINT sp1 | Remove checkpoint |

### COMMIT

```sql
BEGIN;
UPDATE accounts SET balance = balance - 1000 WHERE id = 1;
UPDATE accounts SET balance = balance + 1000 WHERE id = 2;
COMMIT;
```

Both updates commit together. This is a simplified demonstration with known valid accounts and a positive amount; real transfers must validate amounts, account existence and affected rows, handle insufficient funds, and use appropriate concurrency controls.

### ROLLBACK

```sql
BEGIN;
UPDATE accounts SET balance = balance - 2000 WHERE id = 1;
ROLLBACK;
```

The uncommitted update is undone.

### SAVEPOINT

```sql
BEGIN;
UPDATE accounts SET balance = balance + 500 WHERE id = 1;
SAVEPOINT sp1;
UPDATE accounts SET balance = balance + 1500 WHERE id = 2;
ROLLBACK TO SAVEPOINT sp1;
COMMIT;
```

Results when the three examples run in sequence:

| Stage | Arun | Priya |
|---|---:|---:|
| Initial | 10000 | 5000 |
| Transfer committed | 9000 | 6000 |
| Withdrawal rolled back | 9000 | 6000 |
| Savepoint transaction committed | 9500 | 6000 |

### Failed transactions

A constraint violation within an explicit transaction leaves PostgreSQL in an aborted transaction state until a full rollback or a valid rollback to a prior savepoint. Uncommitted changes are not permanently saved.

```sql
BEGIN;
UPDATE accounts SET balance = balance + 1000 WHERE id = 1;
UPDATE accounts SET balance = balance - 20000 WHERE id = 2;
-- Error: CHECK (balance >= 0) violated
ROLLBACK;
```

Run this error example interactively; it is commented out of the script to allow the remaining examples to execute.

## 5. ACID

| Property | Definition | Example |
|---|---|---|
| Atomicity | All or nothing | Failed transfer rolls back all its changes |
| Consistency | Moves between valid states, preserving constraints and invariants | Negative balance rejected |
| Isolation | Controls concurrent transaction interactions | Concurrent seat-booking transactions avoid conflicting results with suitable constraints and transaction logic |
| Durability | Committed changes survive failures under durable configuration | Committed data survives a crash |

### Transaction isolation levels

| SQL isolation level | General behavior |
|---|---|
| Read Uncommitted | May allow dirty reads in some DBMSs; PostgreSQL treats it as Read Committed |
| Read Committed | Reads committed data; each statement can see a newer snapshot (PostgreSQL default) |
| Repeatable Read | Stable transaction snapshot in PostgreSQL; serialization anomalies are still possible |
| Serializable | Successfully committed transactions behave as though executed in a serial order; retries may be required |

```sql
SHOW transaction_isolation;

BEGIN TRANSACTION ISOLATION LEVEL SERIALIZABLE;
SELECT * FROM accounts;
COMMIT;
```

Dirty read: reading another transaction's uncommitted changes. Nonrepeatable read: a repeated read sees a changed value. Phantom read: repeating a predicate query returns a different set of matching rows. Serialization anomaly: committed transactions produce a result incompatible with any serial ordering.

Isolation alone is not a substitute for correct application logic, uniqueness constraints and handling serialization failures.

## Backend applications

- Normalize schemas for users, products and orders.
- Index frequently searched API fields and joins.
- Use query plans to diagnose slow endpoints.
- Group related writes in transactions.
- Maintain integrity in booking, inventory and payment workflows.

Next: Day 9 — Python + PostgreSQL integration, followed by SQLAlchemy and FastAPI.
