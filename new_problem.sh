#!/bin/bash

# Get the problem name from the command line
problem_name=$1

# Create the problem directory
mkdir -p problems/$problem_name

cd problems/$problem_name

# Create the problem file
touch __init__.py solution.py adapter.py test.py

echo '# Tests must have signature of the format def test_*' >> test.py