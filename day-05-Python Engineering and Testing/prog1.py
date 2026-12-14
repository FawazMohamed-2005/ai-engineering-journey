Type Hints: 

def calculate_average(numbers: list[int]) -> float:
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)
def filter_even(l1: list[int])->list[int]:
  return [n for n in numbers if n%2==0]

def find_name(s1: list[str],target: str)->str |None:
  return next((s for s in s1 if s==target),None)

def word_frequency(words: list[str])->dict[str,int]:
  freq={}
  for word in words:
    freq[word]= freq.get(word,0)+1
  return freq
def department_totals(employees: list[dict[str,str|int]])->dict[str,int]:
  totals = {}

  for employee in employees:
      department = employee["department"]
      salary = employee["salary"]

      totals[department] = totals.get(department, 0) + salary

  return totals

Type Hints + docstrings:

def calculate_discount(price: int,percent: float)->float:
   """
    Args:
      price: Price before applying discount
      percent: Percentage of discount to be applied
    
    Returns:
      Amount after applying discount
    
    Raises:
      ValueError: if price or discount is negative or the discount exceeds 100
   """

   if price<0 or percent<0:
      raise ValueError("Invalid price or discount percentage")
   if percent > 100:
      raise ValueError("Discount percentage cannot exceed 100")
   return price * (1 - percent / 100)

def divide(dividend:int,divisor:int)->float:
   """
    Args:
      dividend: The one that needs to be divided
      divisor: The one that divides the dividend
    Returns:
      The value after division
    Raises:
      ValueError if divisor is zero

   """
   if divisor==0:
      raise ValueError("Divisor cannot be negative")

   return dividend/divisor
def highest_marks(l1: list[int])-> int|None:
  return None
from dataclasses import dataclass, asdict
@dataclass
from dataclasses import dataclass, asdict


@dataclass
class Product:
    id: int
    name: str
    price: float
    stock: int = 0

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError("Price cannot be negative")

        if self.stock < 0:
            raise ValueError("Stock cannot be negative")

    def total_value(self) -> float:
        return self.price * self.stock

    def is_available(self) -> bool:
        return self.stock > 0


p1 = Product(101, "Laptop", 50000, 5)
p2 = Product(102, "Mouse", 800)

print(p1.total_value())
print(p1.is_available())
print(p2.is_available())

print(asdict(p1))

products = [
    Product(101, "Laptop", 50000, 5),
    Product(102, "Mouse", 800, 20),
    Product(103, "Keyboard", 1500, 0),
    Product(104, "Monitor", 12000, 8)
]


def available_products(products: list[Product]) -> list[Product]:
    return [
        product for product in products
        if product.is_available()
    ]


def expensive_product(products: list[Product]) -> Product | None:
    return max(
        products,
        key=lambda product: product.price,
        default=None
    )


def total_inventory(products: list[Product]) -> float:
    return sum(product.total_value() for product in products)


print("Available Products:", available_products(products))

print("Most Expensive:", expensive_product(products))

print("Total Inventory Value:", total_inventory(products))

1. 10 and 20
 30 and 40 
 None

2. 10 20 10 30 20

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

def my_decorator(func):

    def wrapper(*args, **kwargs):
        print("Function started")

        result = func(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print(add(10, 20))

from functools import wraps


def my_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result

    return wrapper

import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print(f"Execution time: {end - start:.4f} seconds")

        return result

    return wrapper


@timer
def process_data():
    time.sleep(2)
    return "Processing completed"


print(process_data())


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

def is_even(number: int)-> bool:
    return number % 2 == 0
assert is_even(4)== True, "Test case 1 failed"
assert is_even(5)== False, "Test case 2 failed"

assert is_even(4)
assert not is_even(5)
assert is_even(0)
assert is_even(-4)
assert not is_even(-5)

print("All tests passed")