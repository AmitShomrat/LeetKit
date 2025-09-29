"""
    This file is about to cover general Python topics and methods inspired by YouTube channels and formal docs. 
"""

def bold_text(text: str) -> str:
    return "\033[1m" + text + "\033[0m"

# ================================ Strings ===========================================

def case_fstring ():
    """
        The F String is used to:
        1. String Interpolation (Varible insertion)
        2. Expression Evaluation
        3. Formatting Numbers
        4. Method Calls
        5. Multi-line Strings
    """
    # Defining Variables with 'Type Annotation' saves redundant documentation. 
    # IDE enables better autocomplete and error detection
    # Uses Static analysis. 
    name: str = 'Bob' 
    age: int = 15 

    print(f'My name is {name} and im {age} years old') # String Interpolation.

    print(f'My name is {name} and im {age * 2}') # Expression Evaluation.

    score = 80
    print(f'Grade: {'A' if score >= 90 else 'B' if score >= 80 else 'C'}')

    price: float = 14.90
    print(f'Price: ${price:.2f}') # Formatting Numbers.
    print(f'Percentage: {0.75:.2%}')

    print(f'Uppercase: {name.upper()}') # Method calls.

from string import Template
from typing import Generator
def case_tstring():
    """
        Template strings are a mechanism for custom string processing. 
        They have the full flexibility of Python’s f-strings,
        but return a Template instance that gives access to the static and interpolated (in curly braces) parts of a string before they are combined.
    """
    template: Template = Template("This is $name's template working on python $version")
    result:str = template.substitute(name='Amit', version=3.12)
    identifiers: list[str] = template.get_identifiers()
    print(result)
    print(f"identifiers: {identifiers}")



# ================================ numpy arrays ===========================================
import numpy as np
# Slices-----------------------:
a = np.array([[1, 2,  3, 4], 
              [5, 6,  7, 8],
              [9, 10, 11, 12],
              [13,14,15,16]])

print(bold_text(f"""matrix dimention: {a.ndim} \n a = \n {a} \n"""))
# Retrive the first quadrant of the array: [start:end:step] ',' use for dim seperation.
print(f"1st Quadrant: \n{a[0:2,0:2]}") # [0:2 - first two rows, 0: first two cols]

# Retrive the fourth quadrant of the array
print(f"4th Quadrant: \n{a[2:4,2:4]}") # [0:2 - first two rows, 0: first two cols]

# Retrive the first and the last cols.
print(f"First and last col: \n{a[::,::len(a[0])-1]}") # [:: - All rows, :: -All Cols with steps of the len dim]

# Reverse Rows:
print(f"Matrix reverse rows and cols:\n {a[::-1,::-1]}") # [:: - All rows -1 start from last row to the first, relatively with cols]

# Aritmetimcs basics -----------------------
b = np.array([1,2,3])
scalar = 3
print(f"""
{bold_text(f"Using b = {b}, scalar = {scalar}:")}
    b + scalar = {b + scalar}
    b - scalar = {b - scalar}
    b * scalar = {b * scalar} 
    b / scalar = {b / scalar}
    b ^ scalar = {b ** scalar}
     """)
b = [1,2,3]     
print(f"""
{bold_text("Results of the same operation * using python lists:")}
    b * scalar = {b * scalar}
    Duplicats the list to a now list scalar times
""")

# Math basics ------------------------------
del b # del keyword deleting objects by their references from current scope.
a = np.array(9)
print(f"A sigle element by itself say {a}, is of dimension {a.ndim}")
print(f"Square root of {a} is {np.sqrt(a)}")
print(f"Floor value of sqrt({a / 3}) is {np.floor(np.sqrt(a / 3))}")
print(f"Ceil value of sqrt({a / 3}) is {np.ceil(np.sqrt(a / 3))}")
print(f"Round 2 decibel points value of sqrt({a / 4}) is {np.round(np.sqrt(a / 3),2)}")
print(f"Numpy has also a constants such as pi:  {np.pi}")
a = np.array([2,3,-4])
print(f"The absolute of {a} is {np.abs(a)}\n\n")

# Element-wise arithmetic ------------------------------

a, b = np.array([1,2,3]), np.array([4,5,6])
print(bold_text("with dimensions of 0, 1 the arithmetic is performed 1 by 1, with highr dims it is according linear agebra roles"))
print(f"The addition of {a} + {b} = {a + b}" )
print(f"The subtraction of {a} - {b} = {a - b}" )
print(f"The multiplication of {a} * {b} = {a * b}")
print(f"The division of {a} / {b} = {a / b}")
print(f"{a} to the power of {b} = {a ** b}")
a = np.array([[4, 18,  7, scalar], 
              [5, 20,  scalar, 8],
              [9, 90, 11, 12],
              [13, (scalar-6),15,16]])
print(f"The determinant of \n{a} is: {np.round(np.linalg.det(a))}")              


# ================================ Generators ===========================================

def fibonacci():
    a, b = 0, 1 
    while True:
        yield a
        a, b = b, a+b

def fib_at (fib: Generator, place:int ):
    for _ in range(place - 1):
        next(fib)
    return next(fib)

accumalator: Generator = fibonacci()



if __name__ == '__main__': 
        # case_fstring()    
        # case_tstring()
    # Returns the ith place of fib using Generator.
        # print(fib_at(accumalator, 15))    
    ...
