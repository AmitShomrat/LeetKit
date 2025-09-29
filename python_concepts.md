# Python Concepts & Design Patterns in LeetKit Project

## Overview
This document summarizes Python concepts and design patterns identified in the LeetKit project based on study questions and code analysis.

## 1. Adapter Pattern

### Implementation
```python
# adapter.py
from interfaces.problem_interface import ProblemInterface
from solution import Solution

class TowSumAdapter(ProblemInterface):
    def __init__(self):
        self.solver = Solution()  # Field that references Solution class

    def solve(self, *args, **kwargs):
        return self.solver.twoSum(*args, **kwargs)
```

### Key Concepts
- **Purpose**: Allows incompatible interfaces to work together
- **Adapter Class**: `TowSumAdapter` wraps the `Solution` class
- **Target Interface**: `ProblemInterface` (what clients expect)
- **Adaptee**: `Solution` class (existing implementation)
- **Field Reference**: `self.solver` holds a reference to `Solution` instance

### Study Questions & Answers

#### Q: Where does `self.solver` come from?
**A**: `solver` is a field (instance variable) of the `TowSumAdapter` class that holds a reference to a `Solution` instance created in the constructor.

#### Q: What is the signature `def solve(self, *args, **kwargs)`?
**A**: 
- `self`: Instance of the adapter class
- `*args`: Variable positional arguments (collected into a tuple)
- `**kwargs`: Variable keyword arguments (collected into a dictionary)
- **Purpose**: Flexible signature that can pass through any arguments to the underlying implementation

## 2. Abstract Base Class (ABC) Pattern

### Implementation
```python
# problem_interface.py
from abc import ABC, abstractmethod

class ProblemInterface(ABC):
    @abstractmethod
    def solve(self, *args, **kwargs):
        pass
```

### Key Concepts
- **Purpose**: Defines a contract that all problem solvers must follow
- **Abstract Method**: `solve()` must be implemented by subclasses
- **Interface Segregation**: Ensures consistent API across different problem types

## 3. Strategy Pattern (Implicit)

### Implementation
```python
# solution.py
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Hash map algorithm implementation
        lookup = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in lookup:
                return [lookup[diff], i]
            lookup[num] = i
```

### Key Concepts
- **Purpose**: Encapsulates algorithms and makes them interchangeable
- **Strategy**: The `twoSum` method implements a specific algorithm
- **Context**: The adapter uses this strategy to solve problems

## 4. Composition Pattern

### Implementation
```python
class TowSumAdapter(ProblemInterface):
    def __init__(self):
        self.solver = Solution()  # Composition: has-a relationship
```

### Key Concepts
- **Purpose**: Build complex objects by combining simpler objects
- **Relationship**: Adapter "has-a" Solution (composition, not inheritance)
- **Benefits**: Loose coupling, easier testing, flexible implementation

## Design Pattern Benefits in LeetKit

### 1. **Extensibility**
- Easy to add new problem types by creating new adapters
- Each problem can have its own solution implementation

### 2. **Consistency**
- All problems implement the same `ProblemInterface`
- Uniform API across different problem types

### 3. **Separation of Concerns**
- Adapter handles interface compatibility
- Solution handles algorithm implementation
- Interface defines the contract

### 4. **Testability**
- Each component can be tested independently
- Easy to mock dependencies

## Code Structure Analysis

```
LeetKit/
├── interfaces/
│   └── problem_interface.py    # Abstract base class
├── problems/
│   └── two_sum/
│       ├── adapter.py          # Adapter pattern implementation
│       ├── solution.py         # Strategy pattern implementation
│       └── test.py            # Testing the patterns
```

## Key Learning Points

1. **Field References**: Instance variables hold references to other objects
2. **Flexible Signatures**: `*args, **kwargs` enable transparent argument passing
3. **Interface Contracts**: Abstract base classes enforce consistent APIs
4. **Composition over Inheritance**: "Has-a" relationships are often better than "is-a"
5. **Adapter Benefits**: Wraps existing code to match expected interfaces

## Python Rules & Concepts

### Variable Reassignment vs Object Modification

**Universal Rule**: Variable reassignment (`var = new_value`) never affects the original object, regardless of type.

#### Key Distinction
```python
def example():
    original_list = [1, 2, 3, 4, 5]
    
    # This MODIFIES the original list (mutable)
    original_list.append(6)  # ✅ Affects original
    
    # This REASSIGNS the variable (doesn't affect original)
    original_list = [7, 8, 9]  # ❌ Only changes local reference
```

#### Impact by Object Type

**Mutable Objects (Lists, Dicts, Sets, Custom Objects):**
```python
def modify_mutable():
    my_list = [1, 2, 3]
    my_list = [4, 5, 6]     # ❌ Original list unchanged
    my_list.append(7)       # ✅ Original list modified
    
    my_dict = {'a': 1}
    my_dict = {'b': 2}      # ❌ Original dict unchanged
    my_dict['c'] = 3        # ✅ Original dict modified
```

**Immutable Objects (Strings, Numbers, Tuples):**
```python
def modify_immutable():
    my_string = "hello"
    my_string = "world"     # ❌ Original string unchanged
    # my_string[0] = 'H'    # ❌ Error! Strings are immutable
    
    my_num = 42
    my_num = 100            # ❌ Original number unchanged
```

#### Study Questions & Answers

**Q: Why doesn't `nums = newList` modify the original list?**
**A**: Variable reassignment only changes the local reference. To modify the original list, use:
- `nums[:] = newList` (slice assignment)
- `nums.clear(); nums.extend(newList)`
- `nums.append()`, `nums.remove()`, etc. (direct modification)

**Q: Does this hold true for all variables in Python?**
**A**: Yes! The behavior is consistent across all types:
- **`var = new_value`** → Changes local reference only (all types)
- **`var.method()`** or **`var.attribute = value`** → Modifies actual object (mutable types only)

#### Memory Visualization
```
Caller's scope:     Function scope:
nums → [1,2,3,3,4]  nums → [1,2,3,3,4]  (same object)
                    ↓
                    nums = newList
                    ↓
                    nums → [1,2,3]      (new object)
                    
Caller's scope:     Function scope:
nums → [1,2,3,3,4]  nums → [1,2,3]      (different objects now!)
```

#### Key Terms
- **"Local variable reassignment"**
- **"Reference vs object modification"**
- **"Scope-limited side effect"**
- **"Parameter reassignment doesn't affect caller"**

### Python vs Other Languages

**Important**: This behavior is **unique to Python** and differs significantly from C++ and Java.

#### Language Comparison

**Python (Reference-based)**
```python
def modify_list():
    nums = [1, 2, 3]
    nums = [4, 5, 6]  # ❌ Only changes local reference
    # Original list unchanged!

# Caller's list remains [1, 2, 3]
```

**C++ (Pointer-based)**
```cpp
void modify_list(int* nums) {
    nums = new int[3]{4, 5, 6};  // ❌ Changes local pointer
    // Original array unchanged!
}

void modify_list_ref(int*& nums) {
    nums = new int[3]{4, 5, 6};  // ✅ Changes caller's pointer!
}
```

**Java (Reference-based, but different)**
```java
void modify_list(int[] nums) {
    nums = new int[]{4, 5, 6};  // ❌ Only changes local reference
    // Original array unchanged!
}

void modify_list_content(int[] nums) {
    nums[0] = 4;  // ✅ Modifies original array content
}
```

#### Key Differences

| Language | Parameter Passing | Reassignment Behavior |
|----------|------------------|----------------------|
| **Python** | Pass by reference | Local reference only |
| **C++** | Pass by value/pointer | Local pointer only (unless `&`) |
| **Java** | Pass by reference | Local reference only |

#### Why Python is Different

**1. No Explicit Pointers**
- Python hides pointer mechanics
- All variables are references to objects
- No `&` or `*` operators

**2. Immutable vs Mutable Distinction**
- Python emphasizes this distinction
- C++/Java focus more on memory management

**3. Garbage Collection**
- Python handles memory automatically
- C++ requires manual memory management
- Java has garbage collection but different semantics

#### The Python Way

```python
# Python's approach: Clear separation
def process_data(data):
    # ❌ This doesn't affect caller (reassignment)
    data = new_data
    
    # ✅ This affects caller (modification)
    data.append(item)  # For mutable objects
```

**Summary**: Python's behavior is actually more consistent - reassignment never affects the caller, regardless of object type. This makes the language more predictable once you understand the rule!

## Python Internals

### Dunder Methods

**Dunder** = **D**ouble **Under**score (e.g., `__init__`, `__str__`)

#### What are Dunder Methods?

Dunder methods are **special methods** in Python that define how objects behave with built-in functions and operators.

#### Common Dunder Methods

**1. `__init__` - Constructor**
```python
class Person:
    def __init__(self, name):
        self.name = name

person = Person("Alice")  # Calls __init__
```

**2. `__str__` - String Representation**
```python
class Person:
    def __init__(self, name):
        self.name = name
    
    def __str__(self):
        return f"Person: {self.name}"

person = Person("Alice")
print(person)  # Calls __str__ → "Person: Alice"
```

**3. `__len__` - Length**
```python
class MyList:
    def __init__(self, items):
        self.items = items
    
    def __len__(self):
        return len(self.items)

my_list = MyList([1, 2, 3])
print(len(my_list))  # Calls __len__ → 3
```

**4. `__add__` - Addition**
```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2  # Calls __add__ → Point(4, 6)
```

**5. `__eq__` - Equality**
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

p1 = Person("Alice", 25)
p2 = Person("Alice", 25)
print(p1 == p2)  # Calls __eq__ → True
```

#### Why Use Dunder Methods?

**1. Operator Overloading**
```python
# Without dunder methods
result = obj1.add(obj2)  # Verbose

# With dunder methods
result = obj1 + obj2     # Clean and intuitive
```

**2. Built-in Function Support**
```python
# Without __len__
print(obj.get_length())  # Verbose

# With __len__
print(len(obj))          # Clean and standard
```

**3. String Representation**
```python
# Without __str__
print(f"<Person object at {id(obj)}>")  # Ugly

# With __str__
print(obj)  # Clean and readable
```

#### Complete Example

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def __str__(self):
        return f"Account balance: ${self.balance}"
    
    def __add__(self, other):
        return BankAccount(self.balance + other.balance)
    
    def __eq__(self, other):
        return self.balance == other.balance

# Usage
acc1 = BankAccount(100)
acc2 = BankAccount(200)
acc3 = acc1 + acc2  # Calls __add__

print(acc1)         # Calls __str__
print(acc3)         # Calls __str__
print(acc1 == acc2) # Calls __eq__
```

#### Key Benefits
- **Clean syntax** - Use operators instead of methods
- **Standard behavior** - Works with built-in functions
- **Intuitive** - Objects behave like built-in types
- **Powerful** - Customize object behavior completely

Dunder methods make your classes **behave like built-in Python types**!

### Generators and Yield

#### What are Generators?

Generators are **functions that return an iterator** using the `yield` keyword. They allow you to create iterators without building the entire sequence in memory.

#### Key Concepts

**1. Regular Function vs Generator**
```python
# Regular function - builds entire list in memory
def regular_squares(n):
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result

# Generator - yields one value at a time
def generator_squares(n):
    for i in range(n):
        yield i ** 2  # Pauses here, returns value
```

**2. Memory Efficiency**
```python
# Regular function - uses more memory
squares_list = regular_squares(1000000)  # Creates 1M items in memory

# Generator - uses minimal memory
squares_gen = generator_squares(1000000)  # Creates generator object only
```

#### How Yield Works

**1. Basic Yield**
```python
def count_up_to(max_count):
    count = 1
    while count <= max_count:
        yield count  # Pauses here, returns count
        count += 1   # Resumes here when next() is called

# Usage
counter = count_up_to(3)
print(next(counter))  # 1
print(next(counter))  # 2
print(next(counter))  # 3
# print(next(counter))  # StopIteration error
```

**2. Generator State**
```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a  # Pauses and returns a
        a, b = b, a + b  # Resumes here

# Usage
fib = fibonacci()
for i in range(10):
    print(next(fib))  # 0, 1, 1, 2, 3, 5, 8, 13, 21, 34
```

#### Generator Expressions

**List Comprehension vs Generator Expression**
```python
# List comprehension - creates list in memory
squares_list = [x**2 for x in range(10)]

# Generator expression - creates generator
squares_gen = (x**2 for x in range(10))

# Usage
for square in squares_gen:
    print(square)  # Prints 0, 1, 4, 9, 16, 25, 36, 49, 64, 81
```

#### Practical Examples

**1. Reading Large Files**
```python
def read_large_file(filename):
    with open(filename, 'r') as file:
        for line in file:
            yield line.strip()  # Process one line at a time

# Usage - memory efficient
for line in read_large_file('huge_file.txt'):
    process(line)  # Process line without loading entire file
```

**2. Infinite Sequences**
```python
def infinite_counter(start=0):
    while True:
        yield start
        start += 1

# Usage
counter = infinite_counter(10)
print(next(counter))  # 10
print(next(counter))  # 11
print(next(counter))  # 12
```

**3. Data Processing Pipeline**
```python
def read_numbers():
    for i in range(1, 6):
        yield i

def square_numbers(numbers):
    for num in numbers:
        yield num ** 2

def filter_even(numbers):
    for num in numbers:
        if num % 2 == 0:
            yield num

# Pipeline
numbers = read_numbers()           # 1, 2, 3, 4, 5
squared = square_numbers(numbers)  # 1, 4, 9, 16, 25
evens = filter_even(squared)       # 4, 16

for result in evens:
    print(result)  # 4, 16
```

#### Generator Methods

**1. `send()` - Send values to generator**
```python
def accumulator():
    total = 0
    while True:
        value = yield total  # Receive value from send()
        if value is not None:
            total += value

acc = accumulator()
next(acc)  # Initialize generator
print(acc.send(10))  # 10
print(acc.send(5))   # 15
print(acc.send(3))   # 18
```

**2. `throw()` - Raise exception in generator**
```python
def error_generator():
    try:
        yield 1
        yield 2
    except ValueError:
        yield "Error caught!"

gen = error_generator()
print(next(gen))  # 1
print(gen.throw(ValueError))  # "Error caught!"
```

**3. `close()` - Close generator**
```python
def closable_generator():
    try:
        yield 1
        yield 2
        yield 3
    except GeneratorExit:
        print("Generator closed!")

gen = closable_generator()
print(next(gen))  # 1
gen.close()       # "Generator closed!"
```

#### When to Use Generators

**✅ Use Generators When:**
- Processing large datasets
- Creating infinite sequences
- Building data pipelines
- Memory efficiency is important
- Lazy evaluation is needed

**❌ Don't Use Generators When:**
- You need random access to elements
- You need to iterate multiple times
- The sequence is small and fits in memory
- You need to modify the sequence

#### Key Characteristics

**1. Forward-Only (Incremental Approach)**
```python
def my_generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

gen = my_generator()
print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3

# Can we go back to 2? NO!
# print(previous(gen))  # This doesn't exist!

print(next(gen))  # 4 (can only go forward)
print(next(gen))  # 5
```

**2. State Preservation**
```python
def stateful_generator():
    x = 0
    y = 1
    while x < 5:
        print(f"State before yield: x={x}, y={y}")
        yield x  # Pauses here, stores state
        print(f"State after yield: x={x}, y={y}")
        x += 1
        y *= 2

gen = stateful_generator()
print("1st iteration:")
print(next(gen))  # x=0, y=1

print("\n2nd iteration:")
print(next(gen))  # x=1, y=2 (resumes from exact state)
```

**3. One-Time Consumption**
```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
print(next(fib))  # 0
print(next(fib))  # 1
print(next(fib))  # 1

# Can we get the first value (0) again? NO!
# We'd need to create a new generator
fib2 = fibonacci()  # Start fresh
print(next(fib2))  # 0 (new generator)
```

#### What Generators CAN Do
- **Forward iteration** - `next()`, `send()`
- **Pause and resume** - state preservation
- **One value at a time** - memory efficient
- **Infinite sequences** - never-ending iterators

#### What Generators CANNOT Do
- **Backward iteration** - no `previous()`
- **Random access** - no `gen[5]`
- **Multiple passes** - once consumed, it's done
- **Rewind** - can't go back to beginning

#### Key Benefits

1. **Memory Efficient** - Only holds current value in memory
2. **Lazy Evaluation** - Values computed on demand
3. **Composable** - Easy to chain generators together
4. **Stateful** - Maintains state between calls
5. **Infinite Sequences** - Can create never-ending iterators
6. **Forward-Only** - Incremental approach, no backward access
7. **One-Time Use** - Consumed as you go, no rewind

#### Common Patterns

**1. Generator Function**
```python
def my_generator():
    yield 1
    yield 2
    yield 3
```

**2. Generator Expression**
```python
gen = (x**2 for x in range(10))
```

**3. Generator Class**
```python
class MyGenerator:
    def __init__(self, max_val):
        self.max_val = max_val
    
    def __iter__(self):
        for i in range(self.max_val):
            yield i
```

Generators are **powerful tools for memory-efficient iteration** and **lazy evaluation** in Python!

### Lambda Functions

#### Structure of Lambda Functions

**Basic Syntax:**
```python
lambda arguments: expression
```

#### Breaking it Down

**1. `lambda` keyword** - Always starts with `lambda`
**2. `arguments` (optional)** - Input parameters, no parentheses needed for single argument
**3. `:` colon** - Separates arguments from expression
**4. `expression`** - Single expression only, no `return` statement needed

#### Examples

**No Arguments:**
```python
lambda: "Hello World"
# Equivalent to:
def func():
    return "Hello World"
```

**Single Argument:**
```python
lambda x: x * 2
# Equivalent to:
def func(x):
    return x * 2
```

**Multiple Arguments:**
```python
lambda x, y: x + y
# Equivalent to:
def func(x, y):
    return x + y
```

**With Default Values:**
```python
lambda x, y=10: x + y
# Equivalent to:
def func(x, y=10):
    return x + y
```

#### Usage Examples

**1. With `map()`:**
```python
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]
```

**2. With `filter()`:**
```python
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6]
```

**3. With `sorted()`:**
```python
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
sorted_by_grade = sorted(students, key=lambda x: x[1])
print(sorted_by_grade)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]
```

#### Key Rules

1. **Single expression only** - no statements
2. **No `return` keyword** - expression is automatically returned
3. **No variable assignments** - can't do `lambda x: y = x + 1`
4. **No loops or conditionals** - except ternary operator
5. **Anonymous** - no function name

#### Ternary in Lambda
```python
lambda x: "Even" if x % 2 == 0 else "Odd"
# Equivalent to:
def func(x):
    return "Even" if x % 2 == 0 else "Odd"
```

#### Lambda Limitations

**❌ What Lambda CANNOT Do:**
```python
# ❌ No indentation/loops
lambda x: (for _ in range(x): next(accumulator))

# ❌ No statements
lambda x: 
    for _ in range(x):
        next(accumulator)
```

**✅ What Lambda CAN Do:**
```python
# ✅ Ternary operator
lambda x: "Even" if x % 2 == 0 else "Odd"

# ✅ Function calls
lambda x: next(accumulator)

# ✅ List comprehensions
lambda x: [next(accumulator) for _ in range(x)]
```

Lambda functions are **concise, anonymous functions** for simple operations!

## Useful Keyboard Shortcuts

### Code Editing Shortcuts

#### Indentation Control
- **`Tab`** - Indent selected lines (move right)
- **`Shift + Tab`** - Unindent selected lines (move left)
- **`Ctrl + ]`** - Indent (alternative)
- **`Ctrl + [`** - Unindent (alternative)

#### Text Selection
- **`Ctrl + L`** - Select entire line
- **`Ctrl + Shift + L`** - Select all occurrences of current word
- **`Ctrl + D`** - Select next occurrence of current word
- **`Alt + Click`** - Multi-cursor selection
- **`Ctrl + Alt + ↑/↓`** - Multi-cursor above/below

#### Navigation
- **`Ctrl + G`** - Go to line number
- **`Ctrl + P`** - Quick open file
- **`Ctrl + Shift + P`** - Command palette
- **`Ctrl + Tab`** - Switch between open files
- **`Ctrl + PageUp/PageDown`** - Navigate between tabs

#### Find and Replace
- **`Ctrl + F`** - Find
- **`Ctrl + H`** - Find and replace
- **`Ctrl + Shift + F`** - Find in all files
- **`F3`** - Find next
- **`Shift + F3`** - Find previous

#### Code Formatting
- **`Alt + Shift + F`** - Auto-format document
- **`Ctrl + K, Ctrl + F`** - Format selection
- **`Ctrl + K, Ctrl + C`** - Comment/uncomment line
- **`Ctrl + /`** - Toggle line comment

### Python-Specific Shortcuts

#### Code Execution
- **`Ctrl + F5`** - Run without debugging
- **`F5`** - Start debugging
- **`F9`** - Toggle breakpoint
- **`F10`** - Step over
- **`F11`** - Step into
- **`Shift + F11`** - Step out

#### Terminal
- **`Ctrl + ``** - Toggle terminal
- **`Ctrl + Shift + ``** - New terminal
- **`Ctrl + C`** - Interrupt execution
- **`Ctrl + D`** - Exit terminal

### File Management
- **`Ctrl + N`** - New file
- **`Ctrl + O`** - Open file
- **`Ctrl + S`** - Save file
- **`Ctrl + Shift + S`** - Save as
- **`Ctrl + W`** - Close current file
- **`Ctrl + Shift + W`** - Close all files

### Window Management
- **`Ctrl + B`** - Toggle sidebar
- **`Ctrl + J`** - Toggle panel
- **`Ctrl + Shift + E`** - Focus explorer
- **`Ctrl + Shift + F`** - Focus search
- **`Ctrl + Shift + G`** - Focus source control

### Multi-line Editing
- **`Alt + Shift + I`** - Insert cursor at end of each selected line
- **`Ctrl + Shift + K`** - Delete line
- **`Alt + ↑/↓`** - Move line up/down
- **`Shift + Alt + ↑/↓`** - Copy line up/down

### VS Code/Cursor Specific
- **`Ctrl + K, Ctrl + S`** - Open keyboard shortcuts
- **`Ctrl + K, Ctrl + T`** - Change theme
- **`Ctrl + K, Ctrl + Z`** - Zen mode
- **`Ctrl + Shift + V`** - Open markdown preview
- **`Ctrl + K, V`** - Open markdown preview to side

### Git Integration
- **`Ctrl + Shift + G`** - Source control panel
- **`Ctrl + Enter`** - Commit staged changes
- **`Ctrl + Shift + P`** → "Git: Add" - Stage changes
- **`Ctrl + Shift + P`** → "Git: Commit" - Commit changes

### Debugging Shortcuts
- **`F5`** - Start debugging
- **`Shift + F5`** - Stop debugging
- **`Ctrl + Shift + F5`** - Restart debugging
- **`F9`** - Toggle breakpoint
- **`Ctrl + Shift + F9`** - Remove all breakpoints

### Pro Tips
1. **`Ctrl + Shift + P`** - Access any command
2. **`Ctrl + K, Ctrl + S`** - Customize shortcuts
3. **`Ctrl + ,`** - Open settings
4. **`Ctrl + Shift + X`** - Extensions panel
5. **`Ctrl + R`** - Reload window

These shortcuts will significantly **speed up your coding workflow**! 🚀

## Future Extensions

- **Factory Pattern**: Create adapters based on problem type
- **Observer Pattern**: Notify when problems are solved
- **Command Pattern**: Queue and execute problem-solving commands
- **Template Method**: Define algorithm skeleton with customizable steps

Link for Pythons KeyWords video: 
https://www.youtube.com/watch?v=rKk8XPLysj8
