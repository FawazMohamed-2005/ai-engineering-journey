
# Day 5 - Python Engineering and Testing

Part of my 30-Day AI Engineering and Backend Engineering Journey.

## Learning Objectives

- Understand Python type hints and type annotations.
- Write professional documentation using docstrings.
- Create data models using dataclasses.
- Understand iterables, iterators and generators.
- Implement decorators and closures.
- Follow clean coding principles.
- Write automated tests using Pytest.
- Understand Git branching, merging and pull requests.

---

## 1. Type Hints

Type hints specify the expected data types of variables, function parameters and return values.

### Basic Syntax

```python
name: str = "Arun"
age: int = 25
salary: float = 45000.0
is_active: bool = True
```

### Function Type Hints

```python
def add(a: int, b: int) -> int:
    return a + b
```

### Collection Type Hints

```python
numbers: list[int] = [1, 2, 3]

names: list[str] = ["Arun", "Priya"]

marks: dict[str, int] = {"Arun": 85}

coordinates: tuple[int, int] = (10, 20)

unique_ids: set[int] = {1, 2, 3}
```

### Multiple Possible Types (Union)

```python
def find_name(names: list[str], target: str) -> str | None:
    return next((name for name in names if name == target), None)
```

The function can return either a string or None.

### Functions Without a Return Value

```python
def display(name: str) -> None:
    print(name)
```

### Practical Examples

```python
def calculate_average(numbers: list[int]) -> float:
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def filter_even(numbers: list[int]) -> list[int]:
    return [n for n in numbers if n % 2 == 0]


def word_frequency(words: list[str]) -> dict[str, int]:
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return freq
```

### TypedDict

TypedDict defines the expected structure and value types of a dictionary.

```python
from typing import TypedDict


class Employee(TypedDict):
    name: str
    department: str
    salary: int


def department_totals(
    employees: list[Employee]
) -> dict[str, int]:

    totals = {}

    for employee in employees:
        department = employee["department"]

        totals[department] = (
            totals.get(department, 0)
            + employee["salary"]
        )

    return totals
```

### Important Points

- Python does not automatically enforce type hints at runtime.
- Type hints improve readability and IDE suggestions.
- Static type checkers such as mypy can detect type-related mistakes.
- TypedDict describes dictionary structure but does not validate it at runtime.
- The union syntax using | requires Python 3.10+.

### Use Cases

- FastAPI request and response models.
- Pydantic validation.
- Backend service functions.
- AI processing pipelines.
- Large and maintainable codebases.

---

## 2. Docstrings

Docstrings document the purpose, parameters, return values and exceptions of functions, classes and modules.

### Simple Docstring

```python
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b
```

### Detailed Docstring

```python
def divide(dividend: int, divisor: int) -> float:
    """Divide two numbers.

    Args:
        dividend: Number to be divided.
        divisor: Number used for division.

    Returns:
        Result of the division.

    Raises:
        ValueError: If the divisor is zero.
    """

    if divisor == 0:
        raise ValueError("Divisor cannot be zero")

    return dividend / divisor
```

### Accessing Docstrings

```python
print(divide.__doc__)

help(divide)
```

### Comments vs Docstrings

| Feature | Comments | Docstrings |
|---|---|---|
| Syntax | # comment | Triple quotes |
| Purpose | Explain implementation | Document functionality |
| Accessible at runtime | No | Yes |
| Used by help() | No | Yes |

### Use Cases

- Documenting backend APIs.
- Explaining business logic.
- Documenting reusable functions.
- Generating developer documentation.
- Improving collaboration.

---

## 3. Dataclasses

Dataclasses simplify classes that are primarily used to store structured data.

### Import

```python
from dataclasses import dataclass
```

### Traditional Class

```python
class Employee:

    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary
```

### Using Dataclass

```python
@dataclass
class Employee:
    name: str
    salary: float
```

Usage:

```python
emp = Employee("Arun", 45000)

print(emp.name)
print(emp.salary)
print(emp)
```

Output:

```text
Arun
45000
Employee(name='Arun', salary=45000)
```

### Automatically Generated Methods

Dataclasses automatically generate common methods by default.

| Method | Purpose |
|---|---|
| __init__() | Initialize attributes |
| __repr__() | Readable object representation |
| __eq__() | Compare objects using their fields |

Ordering methods can optionally be generated using order=True.

### Default Values

```python
@dataclass
class Employee:
    name: str
    salary: float
    department: str = "IT"
    is_active: bool = True
```

Fields without defaults should generally appear before fields with defaults.

### Custom Methods

```python
@dataclass
class Employee:
    name: str
    salary: float

    def annual_salary(self) -> float:
        return self.salary * 12
```

### Validation Using __post_init__()

The generated constructor calls __post_init__() after initializing the fields.

```python
@dataclass
class Employee:
    name: str
    salary: float

    def __post_init__(self) -> None:
        if self.salary < 0:
            raise ValueError("Invalid salary")
```

Dataclasses do not automatically enforce the annotated types. Custom validation must be implemented explicitly.

---

## 4. Dataclass Functions and Options

### 4.1 asdict()

Converts a dataclass instance into a dictionary.

```python
from dataclasses import dataclass, asdict


@dataclass
class Product:
    name: str
    price: float


product = Product("Laptop", 50000)

data = asdict(product)

print(data)
```

Output:

```python
{"name": "Laptop", "price": 50000}
```

Use cases:

- JSON serialization.
- API responses.
- Converting internal models into dictionaries.

### 4.2 astuple()

Converts a dataclass instance into a tuple.

```python
from dataclasses import astuple

result = astuple(product)

print(result)
```

Output:

```python
("Laptop", 50000)
```

### 4.3 Dictionary to Dataclass

Use dictionary unpacking to construct an object.

```python
data = {
    "name": "Mouse",
    "price": 800
}

product = Product(**data)
```

Dictionary keys must match the constructor's parameter names.

### 4.4 field(default_factory=...)

Creates independent mutable default values for each object.

```python
from dataclasses import dataclass, field


@dataclass
class Student:
    name: str
    marks: list[int] = field(default_factory=list)


s1 = Student("Arun")
s2 = Student("Priya")

s1.marks.append(85)

print(s1.marks)
print(s2.marks)
```

Output:

```python
[85]
[]
```

For dictionary defaults:

```python
metadata: dict = field(default_factory=dict)
```

### 4.5 frozen=True

Prevents normal reassignment of dataclass attributes.

```python
@dataclass(frozen=True)
class Config:
    host: str
    port: int


config = Config("localhost", 8000)

# Raises FrozenInstanceError
config.port = 9000
```

Note: frozen=True does not make nested mutable objects deeply immutable.

### 4.6 order=True

Generates ordering comparison methods.

```python
@dataclass(order=True)
class Score:
    marks: int


s1 = Score(85)
s2 = Score(95)

print(s1 < s2)
```

Output:

```python
True
```

Fields are compared in their declaration order.

### 4.7 replace()

Creates a new dataclass object with specified fields changed.

```python
from dataclasses import replace

product = Product("Laptop", 50000)

updated = replace(product, price=45000)

print(updated)
```

The original object remains unchanged.

### 4.8 fields()

Returns information about the declared dataclass fields.

```python
from dataclasses import fields

for item in fields(Product):
    print(item.name, item.type)
```

### Dataclass Quick Reference

| Function or Option | Purpose |
|---|---|
| @dataclass | Generate common class methods |
| asdict(obj) | Convert object into dictionary |
| astuple(obj) | Convert object into tuple |
| field() | Customize a field |
| default_factory | Create independent default objects |
| __post_init__() | Initialization logic and validation |
| frozen=True | Prevent normal attribute reassignment |
| order=True | Generate ordering methods |
| replace(obj, ...) | Create a modified copy |
| fields(obj) | Inspect dataclass fields |
| ClassName(**data) | Construct object from dictionary |

### Dataclass Use Cases

- Employee and product models.
- Application configuration.
- Internal backend data models.
- Document metadata.
- AI agent state.
- Structured data processing.

---

## 5. Product Management Using Dataclasses

```python
from dataclasses import dataclass, asdict


@dataclass
class Product:
    id: int
    name: str
    price: float
    stock: int = 0

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError("Invalid price")

        if self.stock < 0:
            raise ValueError("Invalid stock")

    def total_value(self) -> float:
        return self.price * self.stock

    def is_available(self) -> bool:
        return self.stock > 0


products = [
    Product(101, "Laptop", 50000, 5),
    Product(102, "Mouse", 800, 20),
    Product(103, "Keyboard", 1500, 0),
    Product(104, "Monitor", 12000, 8)
]


def available_products(
    products: list[Product]
) -> list[Product]:

    return [
        product
        for product in products
        if product.is_available()
    ]


def expensive_product(
    products: list[Product]
) -> Product | None:

    return max(
        products,
        key=lambda product: product.price,
        default=None
    )


def total_inventory(products: list[Product]) -> float:
    return sum(
        product.total_value()
        for product in products
    )
```

Usage:

```python
print(available_products(products))

print(expensive_product(products))

print(total_inventory(products))

print(asdict(products[0]))
```

Total inventory value:

```text
362000
```

### Important Logic

- total_value() calculates price × stock for one product.
- total_inventory() calculates the combined value of all products.
- max() returns the original product object.
- Dataclass attributes are accessed using product.price, not product["price"].

---

## 6. Iterables and Iterators

### Iterable

An iterable is an object that can provide an iterator.

Examples:

```python
numbers = [10, 20, 30]
name = "Python"
values = (1, 2, 3)
```

### Iterator

An iterator produces the next element on demand and remembers its current position.

### iter()

Creates or obtains an iterator from an iterable.

```python
numbers = [10, 20, 30]

it = iter(numbers)
```

### next()

Retrieves the next element.

```python
print(next(it))
print(next(it))
print(next(it))
```

Output:

```text
10
20
30
```

Calling next() after exhaustion raises StopIteration.

### Default Value

```python
print(next(it, None))
```

Returns None when no more elements are available.

### Independent Iterators

```python
numbers = [10, 20, 30]

a = iter(numbers)
b = iter(numbers)

print(next(a))
print(next(a))
print(next(b))
```

Output:

```text
10
20
10
```

Both iterators maintain independent positions.

### How a For Loop Works Internally

```python
numbers = [10, 20, 30]

it = iter(numbers)

while True:
    try:
        value = next(it)
    except StopIteration:
        break

    print(value)
```

This is approximately how Python consumes an iterator using a for loop.

### Custom Iterator

```python
class EvenNumbers:

    def __init__(self, limit: int):
        self.current = 0
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 2

        return value


for num in EvenNumbers(10):
    print(num)
```

Output:

```text
0
2
4
6
8
10
```

### Iterator Protocol

| Method | Purpose |
|---|---|
| iter(obj) | Obtain an iterator |
| next(it) | Retrieve next value |
| __iter__() | Return an iterator |
| __next__() | Produce next value |
| StopIteration | Signal exhaustion |

---

## 7. Generators vs Iterators

Generators are a convenient way to create iterators.

### Generator Function

```python
def even_numbers(limit: int):
    for i in range(0, limit + 1, 2):
        yield i
```

### Generator Expression

```python
gen = (x*x for x in range(5))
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

### Comparison

| Feature | Iterable List | Iterator | Generator |
|---|---|---|---|
| Stores all elements | Yes | Not necessarily | Not necessarily |
| Supports next() | No | Yes | Yes |
| Maintains current position | No | Yes | Yes |
| Can obtain a fresh iteration | Yes | Not from exhausted iterator itself | Create a new generator |
| State management | Not applicable | Manual or built-in | Automatic |

Every generator is an iterator, but not every iterator is a generator.

### Use Cases

- Large file processing.
- Database cursors.
- Document chunk processing.
- Streaming AI responses.
- RAG pipelines.
- Memory-efficient data processing.

---

## 8. Functions as Objects

Python functions can be assigned to variables, passed as arguments and returned from other functions.

### Assigning a Function

```python
def greet():
    return "Hello"


new_function = greet

print(new_function())
```

Difference:

```python
greet      # Function object
greet()    # Function execution
```

### Passing Functions as Arguments

```python
def greet():
    print("Hello")


def execute(func):
    func()


execute(greet)
```

This concept is used by map(), filter(), sorted() and decorators.

---

## 9. Nested Functions and Closures

### Nested Function

```python
def outer():

    def inner():
        print("Inside inner")

    inner()


outer()
```

### Returning a Function

```python
def outer():

    def inner():
        print("Hello")

    return inner


func = outer()

func()
```

### Closure

A closure allows a function to retain access to variables from its enclosing scope.

```python
def outer(name):

    def inner():
        return f"Hello {name}"

    return inner


func = outer("Arun")

print(func())
```

Output:

```text
Hello Arun
```

Closures form the foundation of many decorators.

---

## 10. Decorators

Decorators allow functions or classes to be modified, extended or registered without changing their original implementation.

### Basic Decorator

```python
def decorator(func):

    def wrapper():
        print("Before execution")

        func()

        print("After execution")

    return wrapper


@decorator
def greet():
    print("Hello")


greet()
```

Output:

```text
Before execution
Hello
After execution
```

### Equivalent Syntax

```python
greet = decorator(greet)
```

The @ syntax applies the decorator when the function is defined.

### return wrapper vs return wrapper()

| Syntax | Behaviour |
|---|---|
| return wrapper | Returns the function object |
| return wrapper() | Executes the wrapper immediately and returns its result |

For a normal wrapping decorator, return wrapper is the intended approach.

---

## 11. Decorators with *args and **kwargs

### Argument Packing

```python
def example(*args, **kwargs):
    print(args)
    print(kwargs)


example("Arun", 25, salary=45000)
```

Output:

```python
("Arun", 25)
{"salary": 45000}
```

- args is a tuple of positional arguments.
- kwargs is a dictionary of keyword arguments.

### Argument Unpacking

```python
def add(a, b):
    return a + b


values = (10, 20)

print(add(*values))
```

```python
values = {"a": 10, "b": 20}

print(add(**values))
```

### General-Purpose Decorator

```python
def decorator(func):

    def wrapper(*args, **kwargs):

        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(10, b=20))
```

Output:

```text
Function started
Function completed
30
```

### Important Logic

```python
args = (10,)
kwargs = {"b": 20}
```

The following forwards the arguments:

```python
func(*args, **kwargs)
```

Returning result preserves the original function's return value.

---

## 12. functools.wraps

Preserves important metadata of the decorated function.

```python
from functools import wraps


def decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper
```

Without wraps(), the decorated function's name would normally become wrapper.

With wraps():

```python
@decorator
def add(a, b):
    """Add two numbers."""
    return a + b


print(add.__name__)
print(add.__doc__)
```

Output:

```text
add
Add two numbers.
```

---

## 13. Practical Decorators

### 13.1 Logging Decorator

```python
from functools import wraps


def logger(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print(f"Calling: {func.__name__}")

        result = func(*args, **kwargs)

        print(f"Completed: {func.__name__}")

        return result

    return wrapper


@logger
def multiply(a, b):
    return a * b


print(multiply(5, 6))
```

Output:

```text
Calling: multiply
Completed: multiply
30
```

### 13.2 Execution Time Decorator

```python
import time
from functools import wraps


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print(f"Execution time: {end-start:.4f}s")

        return result

    return wrapper


@timer
def process_data():
    time.sleep(2)
    return "Completed"


print(process_data())
```

### 13.3 Parameterized Decorators

A decorator factory accepts configuration arguments and returns a decorator.

```python
from functools import wraps


def repeat(times):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for _ in range(times):
                func(*args, **kwargs)

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    print(f"Hello {name}")


greet("Arun")
```

Output:

```text
Hello Arun
Hello Arun
Hello Arun
```

Execution:

```text
repeat(3)
    |
decorator(greet)
    |
wrapper("Arun")
    |
Original function executes 3 times
```

This particular repeat implementation is intended for functions whose return values are not needed.

### Decorator Use Cases

- Authentication and authorization.
- Logging.
- Caching.
- Execution time measurement.
- Retry mechanisms.
- Monitoring.
- API route registration.
- AI workflow instrumentation.

### FastAPI Connection

```python
@app.get("/students")
def get_students():
    return students
```

FastAPI uses parameterized decorators to register API route handlers.

---

## 14. Clean Coding Principles

### DRY - Don't Repeat Yourself

Reuse common logic.

```python
def calculate_tax(price: float) -> float:
    return price * 1.18
```

### KISS - Keep It Simple

Avoid unnecessary conditions.

```python
def is_adult(age: int) -> bool:
    return age >= 18
```

### YAGNI - You Aren't Gonna Need It

Avoid implementing unnecessary features before they are required.

### SRP - Single Responsibility Principle

Keep functions and components focused on a clear responsibility.

```python
def validate_user(user):
    ...


def save_user(user):
    ...


def register_user(user):
    validate_user(user)
    save_user(user)
```

### Guard Clauses

Handle invalid conditions early.

```python
def withdraw(balance: float, amount: float) -> float:

    if amount <= 0:
        raise ValueError("Invalid amount")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

### Refactoring

Improve the internal structure of code without changing its existing behavior.

### PEP 8

Python coding style recommendations:

- Use four-space indentation.
- Use snake_case for variables and functions.
- Use PascalCase for classes.
- Use descriptive variable names.
- Organize imports.
- Avoid unnecessary complexity.

---

## 15. Software Testing

Testing verifies that software behaves as expected.

### Types of Testing

| Type | Purpose |
|---|---|
| Unit testing | Test an individual function or component |
| Integration testing | Test multiple components working together |
| End-to-end testing | Test a complete application workflow |
| Regression testing | Ensure existing functionality still works |

### Assertions

```python
def is_even(number: int) -> bool:
    return number % 2 == 0


assert is_even(4)
assert not is_even(5)
assert is_even(0)
assert is_even(-4)
assert not is_even(-5)
```

### Assertion Syntax

```python
assert condition, "Optional error message"
```

A false condition raises AssertionError.

Assertions should not replace runtime input validation because they can be disabled.

---

## 16. Pytest

Pytest is a framework for automated Python testing.

### Installation

```bash
python -m pip install pytest
```

### Verify Installation

```bash
python -m pytest --version
```

### Project Structure

```text
testing/
├── operations.py
└── test_operations.py
```

### operations.py

```python
def multiply(a: int, b: int) -> int:
    return a * b


def is_even(number: int) -> bool:
    return number % 2 == 0


def withdraw(balance: float, amount: float) -> float:

    if amount <= 0:
        raise ValueError("Invalid amount")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

### test_operations.py

```python
import pytest

from operations import multiply, is_even, withdraw


def test_multiply():
    assert multiply(5, 4) == 20


def test_is_even():
    assert is_even(8)


def test_is_odd():
    assert not is_even(7)


def test_withdraw():
    assert withdraw(1000, 400) == 600


def test_insufficient_balance():
    with pytest.raises(ValueError):
        withdraw(1000, 1500)


def test_invalid_amount():
    with pytest.raises(ValueError):
        withdraw(1000, -100)
```

### Run Tests

```bash
python -m pytest -v
```

Expected:

```text
6 passed
```

### Test Discovery

Pytest automatically discovers test files such as:

```text
test_operations.py
operations_test.py
```

Test functions generally start with test_.

---

## 17. Testing Exceptions

Use pytest.raises() to verify expected exceptions.

```python
def test_invalid_amount():

    with pytest.raises(ValueError):
        withdraw(1000, -100)
```

Checking the exception message:

```python
def test_invalid_amount():

    with pytest.raises(
        ValueError,
        match="Invalid amount"
    ):
        withdraw(1000, -100)
```

The test passes only if the expected exception is raised and any specified message pattern matches.

---

## 18. Parameterized Testing

Run the same test using multiple inputs.

### Syntax

```python
@pytest.mark.parametrize(
    "argument1, argument2",
    [
        (value1, value2),
        (value3, value4)
    ]
)
```

### Example

```python
import pytest

from operations import is_even


@pytest.mark.parametrize("number, expected", [
    (4, True),
    (5, False),
    (0, True),
    (-4, True),
    (-5, False)
])
def test_is_even(number, expected):
    assert is_even(number) == expected
```

Expected:

```text
5 passed
```

### Use Cases

- Multiple input combinations.
- API validation.
- Boundary conditions.
- Invalid inputs.
- Reducing duplicate test code.

---

## 19. Pytest Fixtures

Fixtures provide reusable test data and setup functionality.

### Syntax

```python
@pytest.fixture
def fixture_name():
    return data
```

### Example

```python
import pytest


@pytest.fixture
def employees():
    return [
        {"name": "Arun", "salary": 45000},
        {"name": "Priya", "salary": 55000}
    ]


def test_employee_count(employees):
    assert len(employees) == 2


def test_total_salary(employees):

    total = sum(
        emp["salary"] for emp in employees
    )

    assert total == 100000
```

Pytest automatically supplies the fixture result to tests requesting it by name.

### Fixture Scopes

| Scope | Lifetime |
|---|---|
| function | Each requesting test |
| class | Test class |
| module | Python test module |
| package | Test package |
| session | Entire test session |

Example:

```python
@pytest.fixture(scope="module")
def sample_data():
    return [10, 20, 30]
```

### Fixtures with Cleanup

```python
@pytest.fixture
def sample_file(tmp_path):

    path = tmp_path / "sample.txt"

    path.write_text("Hello")

    yield path

    # Optional cleanup after the test
```

Pytest's tmp_path fixture provides a temporary directory for each test.

### Use Cases

- Test databases.
- Sample users.
- Authentication tokens.
- API test clients.
- Temporary files.
- Reusable configurations.

---

## 20. Arrange - Act - Assert

AAA is a pattern for organizing tests.

```python
def test_withdraw():

    # Arrange
    balance = 1000
    amount = 400

    # Act
    result = withdraw(balance, amount)

    # Assert
    assert result == 600
```

| Stage | Purpose |
|---|---|
| Arrange | Prepare inputs and dependencies |
| Act | Execute functionality |
| Assert | Verify output |

---

## 21. Useful Pytest Commands

| Command | Purpose |
|---|---|
| pytest | Run all discovered tests |
| pytest -v | Verbose output |
| pytest -q | Compact output |
| pytest -x | Stop after first failure |
| pytest -s | Show print statements |
| pytest --lf | Run previously failed tests |
| pytest -k withdraw | Run matching tests |
| pytest --maxfail=2 | Stop after two failures |
| pytest test_operations.py | Run specific file |
| pytest test_operations.py::test_withdraw | Run specific test |

### Test Coverage

Install coverage plugin:

```bash
python -m pip install pytest-cov
```

Run:

```bash
python -m pytest --cov=operations --cov-report=term-missing
```

Coverage measures which application code was executed during testing.

100% coverage does not guarantee bug-free software.

---

## 22. Git Branching and Merging

A branch provides an independent line of development.

### Check Repository

```bash
git status
git remote -v
git branch
```

### Create a Branch

```bash
git branch feature/day-05-python
```

### Switch Branch

```bash
git switch feature/day-05-python
```

### Create and Switch Together

```bash
git switch -c feature/day-05-python
```

### Stage Changes

```bash
git add .
git status
```

### Commit

```bash
git commit -m "feat: complete Day 5 Python engineering"
```

### Push Feature Branch

```bash
git push -u origin feature/day-05-python
```

The -u option establishes the upstream tracking relationship.

### Merge Locally

```bash
git switch main
git merge feature/day-05-python
git push origin main
```

Alternatively, merge through a GitHub pull request.

### Pull Request Workflow

1. Push the feature branch.
2. Open the GitHub repository.
3. Create a pull request.
4. Select main as the base branch.
5. Review the changes.
6. Merge the pull request.
7. Synchronize the local main branch.

### Synchronize Local Repository

```bash
git switch main
git pull origin main
```

### Delete a Merged Local Branch

```bash
git branch -d feature/day-05-python
```

### Delete Remote Branch

```bash
git push origin --delete feature/day-05-python
```

Delete branches only after confirming the required changes have been merged.

### View Branch History

```bash
git log --oneline --graph --all
```

### Git Quick Reference

| Command | Purpose |
|---|---|
| git status | Check working tree |
| git branch | List local branches |
| git branch -a | List local and remote-tracking branches |
| git switch | Switch branch |
| git switch -c | Create and switch branch |
| git add | Stage files |
| git commit | Record changes locally |
| git push | Upload commits |
| git pull | Fetch and integrate remote changes |
| git fetch | Update remote-tracking information |
| git merge | Combine branch histories |
| git branch -d | Delete merged local branch |
| git diff | Inspect unstaged changes |
| git diff --cached | Inspect staged changes |

---

## 23. Recommended Project Structure

```text
day-05-python-engineering/
├── type_hints.py
├── docstrings.py
├── dataclasses_demo.py
├── iterators.py
├── decorators.py
├── clean_code.py
├── testing/
│   ├── operations.py
│   └── test_operations.py
├── requirements.txt
├── .gitignore
└── README.md
```

### requirements.txt

```text
pytest
pytest-cov
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### .gitignore

```gitignore
__pycache__/
*.pyc
.pytest_cache/
.coverage
htmlcov/
.venv/
venv/
.env
```

---

## 24. Common Mistakes and Lessons Learned

- Assuming type hints enforce runtime validation.
- Forgetting the -> syntax for return type annotations.
- Forgetting empty-list validation.
- Using dictionaries without specifying key and value types.
- Using mutable dataclass defaults without default_factory.
- Assuming dataclasses automatically validate all fields.
- Accessing object attributes using dictionary syntax.
- Confusing iterables with iterators.
- Attempting to reuse exhausted generators.
- Forgetting StopIteration in custom iterators.
- Returning wrapper() instead of wrapper.
- Forgetting to forward *args and **kwargs.
- Forgetting to return the original function's result.
- Forgetting functools.wraps.
- Confusing positional and keyword argument order.
- Using incorrect exception messages.
- Using assertions instead of application validation.
- Testing only successful inputs and ignoring edge cases.
- Forgetting Pytest test naming conventions.
- Committing generated files or environment secrets.
- Force-pushing without understanding the consequences.

---

## 25. Applications in Backend and AI Engineering

### Backend Engineering

- Type hints for API contracts.
- Pydantic models for runtime validation.
- Dataclasses for internal data models.
- Decorators for route registration.
- Logging and performance measurement.
- Unit and integration testing.
- Modular application architecture.
- Git-based collaboration.

### AI Engineering

- Dataclasses for document metadata.
- Structured application configuration.
- Iterators for processing document collections.
- Generators for streaming LLM responses.
- Decorators for logging model calls.
- Measuring RAG retrieval latency.
- Testing AI application components.
- Maintaining reusable AI workflows.

---

## Day 5 Outcome

Covered Python engineering fundamentals, including:

- Type hints and TypedDict.
- Docstrings.
- Dataclasses and data modeling.
- Iterators and generators.
- Closures and decorators.
- Clean coding principles.
- Automated unit testing.
- Pytest fixtures and parameterized testing.
- Git branches and pull requests.

Status: Completed

Next: Day 6 - SQL and PostgreSQL Fundamentals
