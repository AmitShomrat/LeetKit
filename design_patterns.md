# Design Patterns in LeetKit Project

## Overview
This document summarizes the design patterns identified in the LeetKit project based on study questions and code analysis.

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

## Future Extensions

- **Factory Pattern**: Create adapters based on problem type
- **Observer Pattern**: Notify when problems are solved
- **Command Pattern**: Queue and execute problem-solving commands
- **Template Method**: Define algorithm skeleton with customizable steps
