# LeetKit 🚀

A structured Python framework for solving LeetCode problems with clean architecture and design patterns.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Design Patterns](#design-patterns)
- [Getting Started](#getting-started)
- [Adding New Problems](#adding-new-problems)
- [Running Tests](#running-tests)
- [Available Problems](#available-problems)
- [Contributing](#contributing)

## 🎯 Overview

LeetKit is designed to help you practice coding problems systematically while learning important design patterns. Each problem follows a consistent structure with:

- **Clean Architecture**: Separation of concerns with adapters, solutions, and interfaces
- **Design Patterns**: Adapter, Strategy, and Abstract Base Class patterns
- **Comprehensive Testing**: Unit tests for every problem
- **Easy Extension**: Simple script to add new problems

## 🎯 Daily Goal

**Target: Solve at least 3 LeetCode problems per day!** 🚀

This project is structured to support consistent daily practice. Each problem you add to LeetKit represents progress toward your coding interview preparation and algorithmic thinking skills. The systematic approach with design patterns ensures you're not just solving problems, but building a solid foundation for software engineering.

## 🏗️ Project Structure

```
LeetKit/
├── interfaces/
│   ├── __init__.py
│   └── problem_interface.py      # Abstract base class for all problems
├── problems/
│   ├── two_sum/                  # Two Sum problem
│   │   ├── __init__.py
│   │   ├── adapter.py           # Adapter pattern implementation
│   │   ├── solution.py          # Algorithm implementation
│   │   └── test.py              # Unit tests
│   └── palindrom_number/        # Palindrome Number problem
│       ├── __init__.py
│       ├── adapter.py
│       ├── solution.py
│       └── test.py
├── tests/
│   └── __init__.py
├── tools/                        # Utility scripts
├── new_problem.sh               # Script to create new problems
├── requirements.txt             # Python dependencies
├── design_patterns.md          # Design patterns documentation
└── README.md                   # This file
```

## 🎨 Design Patterns

This project demonstrates several important design patterns:

### 1. **Adapter Pattern**
- Wraps existing solution implementations to match a common interface
- Allows different problem types to have consistent APIs

### 2. **Strategy Pattern**
- Encapsulates different algorithms (solutions) in separate classes
- Makes algorithms interchangeable and testable

### 3. **Abstract Base Class (ABC) Pattern**
- Defines a contract that all problem solvers must follow
- Ensures consistent interface across all problems

### 4. **Composition Pattern**
- Adapters use composition ("has-a" relationship) with solution classes
- Promotes loose coupling and flexibility

For detailed explanations, see [design_patterns.md](design_patterns.md).

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd LeetKit
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run tests to verify setup**
   ```bash
   python -m pytest problems/ -v
   ```

## ➕ Adding New Problems

Use the provided script to quickly scaffold a new problem:

```bash
./new_problem.sh problem_name
```

This creates:
- `problems/problem_name/` directory
- `__init__.py`, `solution.py`, `adapter.py`, `test.py` files

### Manual Setup

1. **Create problem directory**
   ```bash
   mkdir problems/your_problem_name
   cd problems/your_problem_name
   ```

2. **Create required files**
   ```bash
   touch __init__.py solution.py adapter.py test.py
   ```

3. **Implement the solution**
   ```python
   # solution.py
   class Solution:
       def your_method(self, *args, **kwargs):
           # Your algorithm implementation
           pass
   ```

4. **Create the adapter**
   ```python
   # adapter.py
   from interfaces.problem_interface import ProblemInterface
   from .solution import Solution

   class YourProblemAdapter(ProblemInterface):
       def __init__(self):
           self.solver = Solution()

       def solve(self, *args, **kwargs):
           return self.solver.your_method(*args, **kwargs)
   ```

5. **Write tests**
   ```python
   # test.py
   import unittest
   from .adapter import YourProblemAdapter

   class TestYourProblem(unittest.TestCase):
       def setUp(self):
           self.problem = YourProblemAdapter()

       def test_case_1(self):
           # Your test cases
           pass
   ```

## 🧪 Running Tests

### Run all tests
```bash
python -m pytest problems/ -v
```

### Run tests for a specific problem
```bash
python -m pytest problems/two_sum/ -v
```

### Run with coverage
```bash
python -m pytest problems/ --cov=problems --cov-report=html
```

### Run individual test files
```bash
python -m unittest problems.two_sum.test
python -m unittest problems.palindrom_number.test
```

## 📚 Available Problems

### 1. Two Sum
- **Problem**: Find two numbers in an array that add up to a target
- **Algorithm**: Hash map approach
- **Time Complexity**: O(n)
- **Space Complexity**: O(n)

**Example:**
```python
adapter = TwoSumAdapter()
result = adapter.solve([2, 7, 11, 15], 9)  # Returns [0, 1]
```

### 2. Palindrome Number
- **Problem**: Determine if an integer is a palindrome
- **Algorithm**: Reverse half of the number
- **Time Complexity**: O(log n)
- **Space Complexity**: O(1)

**Example:**
```python
adapter = PalindromNumberAdapter()
result = adapter.solve(121)  # Returns True
result = adapter.solve(-121)  # Returns False
```

## 🔧 Development

### Code Style
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write comprehensive docstrings

### Testing Guidelines
- Write tests for all edge cases
- Use descriptive test method names
- Aim for high test coverage

### Adding Dependencies
```bash
pip install new_package
pip freeze > requirements.txt
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Add your problem following the established pattern
4. Write comprehensive tests
5. Commit your changes (`git commit -m 'Add amazing problem'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Problem Submission Guidelines

- Follow the existing directory structure
- Implement the Adapter pattern
- Include comprehensive test cases
- Add problem description in docstrings
- Update this README with problem details

## 📖 Learning Resources

- [Design Patterns Documentation](design_patterns.md)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [unittest Documentation](https://docs.python.org/3/library/unittest.html)
- [PEP 8 Style Guide](https://pep8.org/)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- LeetCode for providing the problem platform
- The Python community for excellent documentation and tools
- Design pattern principles from the Gang of Four

---

**Happy Coding! 🎉**

*Remember: The goal is not just to solve problems, but to understand the underlying patterns and principles that make code maintainable and extensible.*
