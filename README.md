# Daily Python Practice

A collection of Python exercises organized by day. The repository focuses on
fundamental concepts, small scripts, assignments, and hands-on practice.

## Topics Covered

- Printing and basic input/output
- Variables and arithmetic
- Conditional statements
- Loops and iteration
- Functions
- Lists
- Tuples
- Sets
- Dictionaries
- Password validation and banking examples
- Warehouse order and inventory processing

## Repository Structure

```text
.
├── day-1/       Basics, conditions, loops, functions, and calculator exercises
├── day-2/       Password validation exercise
├── day-3/       Lists, tuples, sets, dictionaries, and student assignments
├── day-4/       Order fulfillment using collections
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- No third-party packages are required

## Run an Exercise

Clone the repository and run a script from the repository root:

```bash
git clone https://github.com/deepu999-svg/Daily_Practice.git
cd Daily_Practice
python day-4/assignment.py
```

Replace `day-4/assignment.py` with another script to run it.

Some scripts, including `day-1/test_day1.py` and `day-2/assignments.py`, ask
for terminal input. Interactive scripts can be stopped with `Ctrl+C`.

## Day 4 Assignment

[day-4/assignment.py](day-4/assignment.py) processes a list of customer orders
against warehouse stock. It demonstrates:

- Extracting unique values with a set
- Iterating over and unpacking tuples
- Updating and checking a dictionary
- Recording fulfilled and failed orders
- Calculating customer totals
- Finding never-ordered inventory items
- Using a dictionary comprehension for low-stock alerts
