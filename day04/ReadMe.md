
# Day 4 - Advanced Python Data Handling

Part of my 30-Day AI Engineering and Backend Engineering Journey.

## Learning Objectives

- Write concise and readable Python code.
- Transform and filter structured data.
- Understand lambda functions and functional programming.
- Perform sorting and data aggregation.
- Understand generators and lazy evaluation.
- Improve memory efficiency.
- Implement modular and maintainable applications.

---

## 1. List Comprehension

List comprehension provides a concise way to create lists from existing iterables.

### Syntax

```python
[expression for item in iterable]
```

### Example

```python
numbers = [1, 2, 3, 4, 5]

squares = [x*x for x in numbers]
```

Output:

```python
[1, 4, 9, 16, 25]
```

### Filtering

```python
[expression for item in iterable if condition]
```

Example:

```python
evens = [x for x in numbers if x % 2 == 0]
```

### Conditional Transformation

```python
[value_if_true if condition else value_if_false for item in iterable]
```

Example:

```python
values = [10, -5, 20, -8]

result = [0 if x < 0 else x for x in values]
```

Output:

```python
[10, 0, 20, 0]
```

### Use Cases

- Filtering API responses.
- Cleaning datasets.
- Extracting specific fields.
- Transforming numerical data.
- Processing lists of dictionaries.

---

## 2. Dictionary Comprehension

Dictionary comprehension creates dictionaries from iterables.

### Syntax

```python
{key_expression: value_expression for item in iterable}
```

### Example

```python
numbers = [1, 2, 3, 4]

result = {x: x*x for x in numbers}
```

Output:

```python
{1: 1, 2: 4, 3: 9, 4: 16}
```

### Filtering Dictionaries

```python
products = {
    "Laptop": 65000,
    "Mouse": 800,
    "Keyboard": 1500
}

result = {
    name: price
    for name, price in products.items()
    if price > 1000
}
```

### Dictionary Methods

```python
data.keys()
data.values()
data.items()
data.get(key, default_value)
```

| Method | Purpose |
|---|---|
| keys() | Provides dictionary keys |
| values() | Provides dictionary values |
| items() | Provides key-value pairs |
| get() | Retrieves a value with an optional default |

### Use Cases

- Generating reports.
- Creating lookup tables.
- Transforming JSON data.
- Preparing API responses.
- Mapping employee IDs to records.

Note: Duplicate dictionary keys overwrite existing values.

---

## 3. Lambda Functions

A lambda is an anonymous function containing a single expression.

### Syntax

```python
lambda arguments: expression
```

### Examples

```python
square = lambda x: x*x

addition = lambda a, b: a+b

eligible = lambda age: age >= 18
```

### Conditional Lambda

```python
maximum = lambda a, b: a if a >= b else b
```

### Using Lambda with max() and min()

```python
highest = max(
    employees,
    key=lambda emp: emp["salary"]
)

lowest = min(
    employees,
    key=lambda emp: emp["salary"]
)
```

Handling empty collections:

```python
highest = max(
    employees,
    key=lambda emp: emp["salary"],
    default=None
)
```

The key function determines what is compared.
max() and min() return the original selected element.

### Use Cases

- Custom sorting.
- Selecting maximum or minimum records.
- Filtering collections.
- Short data transformations.

Prefer regular functions for complex or reusable logic.

---

## 4. map()

map() applies a function to each element of an iterable.

### Syntax

```python
map(function, iterable)
```

### Example

```python
numbers = [1, 2, 3, 4]

result = list(map(lambda x: x*x, numbers))
```

Output:

```python
[1, 4, 9, 16]
```

### Extracting Dictionary Fields

```python
names = list(
    map(lambda emp: emp["name"], employees)
)
```

### Use Cases

- Extracting fields from records.
- Converting data types.
- Normalizing data.
- Applying mathematical transformations.

map() returns a lazy iterator in Python 3.

---

## 5. filter()

filter() selects elements for which a function returns a truthy value.

### Syntax

```python
filter(function, iterable)
```

### Example

```python
numbers = [1, 2, 3, 4, 5, 6]

result = list(
    filter(lambda x: x % 2 == 0, numbers)
)
```

Output:

```python
[2, 4, 6]
```

### Filtering Dictionaries

```python
result = list(
    filter(
        lambda emp: emp["salary"] >= 45000,
        employees
    )
)
```

### Combining map() and filter()

```python
result = list(
    map(
        lambda x: x*x,
        filter(lambda x: x % 2 == 0, numbers)
    )
)
```

### map() vs filter()

| Feature | map() | filter() |
|---|---|---|
| Purpose | Transform elements | Select elements |
| Output count | Same for one input iterable | Same or fewer |
| Return type | Iterator | Iterator |

### Use Cases

- Filtering valid records.
- Selecting active users.
- Removing unwanted data.
- Filtering search results.
- Preparing AI datasets.

---

## 6. Sorting

Python provides sort() and sorted() for ordering data.

### Syntax

```python
list.sort(key=None, reverse=False)

sorted(iterable, key=None, reverse=False)
```

### Example

```python
numbers = [5, 2, 8, 1]

ascending = sorted(numbers)

descending = sorted(numbers, reverse=True)
```

### sort() vs sorted()

| Feature | sort() | sorted() |
|---|---|---|
| Modifies original list | Yes | No |
| Return value | None | New list |
| Supports other iterables | No | Yes |

### Sorting Dictionaries

```python
result = sorted(
    employees,
    key=lambda emp: emp["salary"],
    reverse=True
)
```

### Sorting Using Multiple Conditions

Salary descending and age ascending:

```python
result = sorted(
    employees,
    key=lambda emp: (
        -emp["salary"],
        emp["age"]
    )
)
```

### Multiple Sorting Rules

For numeric values:

| Requirement | Key |
|---|---|
| Both ascending | (a, b) |
| First descending | (-a, b) |
| Second descending | (a, -b) |
| Both descending | (a, b), reverse=True |

Python sorting is stable. Elements with equal sorting keys retain their original relative order.

### Combining filter(), sorted() and map()

```python
result = list(
    map(
        lambda emp: emp["name"],
        sorted(
            filter(
                lambda emp: emp["salary"] >= 45000,
                employees
            ),
            key=lambda emp: emp["salary"],
            reverse=True
        )
    )
)
```

### Use Cases

- Employee rankings.
- Product price ordering.
- Leaderboards.
- Search result ranking.
- Sorting API responses.

---

## 7. enumerate()

enumerate() provides a counter and a value while iterating.

### Syntax

```python
enumerate(iterable, start=0)
```

### Example

```python
tasks = ["Python", "SQL", "FastAPI"]

for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")
```

Output:

```text
1. Python
2. SQL
3. FastAPI
```

### Filtering Indices

```python
marks = [35, 85, 27, 90, 65, 32]

result = [
    index
    for index, mark in enumerate(marks)
    if mark >= 40
]
```

Output:

```python
[1, 3, 4]
```

### Use Cases

- Numbered reports.
- Finding matching indices.
- Displaying records.
- Tracking positions during iteration.

---

## 8. zip()

zip() combines corresponding elements from multiple iterables.

### Syntax

```python
zip(iterable1, iterable2, ...)
```

### Example

```python
names = ["Arun", "Priya", "Rahul"]
marks = [85, 92, 76]

result = list(zip(names, marks))
```

Output:

```python
[("Arun", 85), ("Priya", 92), ("Rahul", 76)]
```

### Creating Dictionaries

```python
result = dict(zip(names, marks))
```

### Combining Multiple Lists

```python
names = ["Arun", "Priya"]
ages = [23, 25]
salaries = [35000, 55000]

result = [
    {
        "name": name,
        "age": age,
        "salary": salary
    }
    for name, age, salary in zip(
        names, ages, salaries
    )
]
```

### Unequal Lengths

By default, zip() stops at the shortest iterable.

```python
list(zip([1, 2, 3], ["A", "B"]))
```

Output:

```python
[(1, "A"), (2, "B")]
```

Use strict=True to detect unequal lengths in Python 3.10+.

```python
list(zip(a, b, strict=True))
```

### Use Cases

- Combining related datasets.
- Creating structured records.
- Mapping labels to values.
- Preparing API responses.
- Combining document IDs and embeddings.

---

## 9. Data Aggregation

Aggregation combines multiple records into summarized results.

### Calculate Total Salary

```python
total = sum(
    emp["salary"] for emp in employees
)
```

### Calculate Average Salary

```python
def average_salary(employees):
    if not employees:
        return 0

    return sum(
        emp["salary"] for emp in employees
    ) / len(employees)
```

### Department-wise Salary Totals

```python
def department_totals(employees):
    totals = {}

    for emp in employees:
        department = emp["department"]

        totals[department] = (
            totals.get(department, 0)
            + emp["salary"]
        )

    return totals
```

### Department-wise Employee Count

```python
def department_count(employees):
    counts = {}

    for emp in employees:
        department = emp["department"]

        counts[department] = (
            counts.get(department, 0) + 1
        )

    return counts
```

### Use Cases

- Analytics dashboards.
- Department statistics.
- Transaction summaries.
- Counting API requests.
- Frequency counting.
- Database-style grouping and aggregation.

This concept is closely related to SQL GROUP BY.

---

## 10. Generators and yield

Generators produce values on demand instead of storing all generated values in memory.

### Syntax

```python
def generator_function():
    yield value
```

### Example

```python
def generate_numbers(n):
    for i in range(1, n+1):
        yield i
```

### Using next()

```python
gen = generate_numbers(3)

print(next(gen))
print(next(gen))
print(next(gen))
```

Output:

```text
1
2
3
```

Calling next() after exhaustion raises StopIteration.

### Using a for Loop

```python
for number in generate_numbers(5):
    print(number)
```

### return vs yield

| return | yield |
|---|---|
| Ends function execution | Suspends execution |
| Returns a result | Produces a value |
| Does not resume execution | Resumes from the paused state |

### Generator Expressions

List comprehension:

```python
result = [x*x for x in range(5)]
```

Generator expression:

```python
result = (x*x for x in range(5))
```

### Generator Exhaustion

```python
gen = (x for x in range(3))

print(list(gen))
print(list(gen))
```

Output:

```python
[0, 1, 2]
[]
```

Generators cannot automatically restart once exhausted.

### Reading Large Files

```python
def get_errors(filename):
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith("ERROR"):
                yield line
```

Usage:

```python
for error in get_errors("server.log"):
    print(error)
```

### Memory Efficiency

Generating n numbers:

- List-based approach: O(n) auxiliary storage.
- Simple generator approach: O(1) auxiliary storage.
- Both require O(n) time to produce all n values.

Converting a generator into a list removes the memory benefit of consuming values individually.

### Use Cases

- Processing large documents.
- Reading server logs.
- Streaming LLM responses.
- Processing large datasets.
- RAG document pipelines.
- Lazy data processing.

---

## 11. Understanding Data Types

Always understand the type of the element being processed.

| Collection | Individual Element | Access |
|---|---|---|
| List of integers | Integer | x |
| List of strings | String | x |
| List of tuples | Tuple | x[0] |
| List of dictionaries | Dictionary | x["key"] |
| List of objects | Object | x.attribute |

Example:

```python
employees = [
    {"name": "Arun", "salary": 45000}
]
```

Correct:

```python
employees[0]["salary"]
```

Incorrect:

```python
employees["salary"]
```

Understanding data structures is essential when combining map(), filter(), sorted() and comprehensions.

---

## 12. Refactoring and Clean Code

Refactoring improves the internal structure of code without changing its existing behavior.

### Principles

- Use meaningful variable names.
- Avoid unnecessary complexity.
- Separate responsibilities.
- Avoid duplicate code.
- Prefer readability.
- Handle edge cases.
- Use appropriate data structures.
- Keep functions focused on one responsibility.

### Example

Instead of unnecessary Boolean expressions:

```python
lambda x: True if x >= 18 else False
```

Use:

```python
lambda x: x >= 18
```

---

## 13. Mini-Project: Employee Data Analyzer

A modular Python application for processing and analyzing employee records.

### Features

- Display employee records.
- Filter employees by department.
- Find the highest-paid employee.
- Sort employees by salary and age.
- Calculate average salary.
- Calculate department-wise salary totals.
- Count employees by department.
- Generate annual salary reports.
- Generate salary increment reports.
- Generate high-salary employees lazily.
- Generate formatted employee reports.

### Project Structure

```text
day-04-python-data-handling/
├── data.py
├── operations.py
├── main.py
└── README.md
```

| File | Responsibility |
|---|---|
| data.py | Employee dataset |
| operations.py | Data processing functions |
| main.py | Program execution |
| README.md | Project documentation |

### How to Run

```bash
python main.py
```

### Technologies Used

- Python 3
- Python standard library
- Git
- GitHub

No external packages are required.

---

## 14. Common Mistakes and Lessons Learned

- Using .items() on a list.
- Accessing dictionaries using incorrect numeric indices.
- Accessing tuples using dictionary keys.
- Forgetting quotation marks around string keys.
- Forgetting that dictionary keys are case-sensitive.
- Confusing filtering with conditional transformation.
- Using incomplete conditional expressions inside lambda.
- Passing unsupported key arguments to filter().
- Incorrectly applying reverse=True to multiple sorting keys.
- Forgetting that range() excludes its ending value.
- Forgetting that map(), filter() and zip() return iterators.
- Attempting to reuse exhausted generators.
- Using yield outside a function.
- Opening existing files in write mode when intending to read.
- Concatenating strings and integers without conversion.
- Forgetting to handle empty collections.

---

## 15. Applications in Backend and AI Engineering

### Backend Engineering

- Processing database records.
- Transforming JSON responses.
- Filtering and sorting API results.
- Generating analytical reports.
- Processing logs.
- Preparing structured data.

### AI Engineering

- Cleaning datasets.
- Processing documents.
- Preparing metadata.
- Filtering retrieved documents.
- Streaming model responses.
- Building memory-efficient data pipelines.
- Mapping documents to embeddings.

---

## Day 4 Outcome

Practiced advanced Python data handling through individual coding exercises and a modular Employee Data Analyzer project.

The focus was independent implementation, debugging, readable code, understanding data structures and applying Python concepts to practical engineering problems.

Status: Completed

Next: Day 5 - Python Engineering, Testing and Assessment
