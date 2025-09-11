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

## Future Extensions

- **Factory Pattern**: Create adapters based on problem type
- **Observer Pattern**: Notify when problems are solved
- **Command Pattern**: Queue and execute problem-solving commands
- **Template Method**: Define algorithm skeleton with customizable steps
