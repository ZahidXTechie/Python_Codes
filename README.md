# Python Codes

A small, hands-on collection of Python programs built to make core programming ideas easier to explore. Each file focuses on a specific concept or task, so you can open a script, follow the code, and run it on its own.

## Objective

This repository is a practical learning space for Python fundamentals. It demonstrates how common language features work through short examples, simple calculations, and beginner-friendly exercises.

## What you'll find

| Topic | Examples |
| --- | --- |
| **Python fundamentals** | `hello.py`, `variables.py`, `strings.py`, `concatenate.py`, `identity.py` |
| **Conditions and loops** | `conditionals.py`, `loops.py`, `odd_even.py`, `negative.py`, `three_num.py` |
| **Functions and recursion** | `functions.py`, `lambda.py`, `recursive.py`, `non-recurisve.py`, `factorial.py`, `fibonacci.py` |
| **Collections and operations** | `data_structures.py`, `dictionary.py`, `tuples.py`, `bitwise.py`, `filter.py` |
| **Object-oriented programming** | `oops.py`, `inheritance.py`, `polymorphism.py`, `get_set.py`, `decorators.py` |
| **Problem-solving exercises** | `average.py`, `prime.py`, `palindrome.py`, `swap.py`, `random_num.py`, `trianlge.py` |
| **Small applications** | `calculator.py`, `simple_interest.py`, `electricity.py`, `shopping.py` |
| **Job search example** | `job_search.py` and `jobs.csv` |

## Features

- **Focused examples:** each Python file demonstrates a small topic or task.
- **Beginner-friendly practice:** explore variables, conditions, loops, functions, and common collections.
- **Problem-solving exercises:** try number, string, and sequence problems such as prime checks and Fibonacci numbers.
- **Object-oriented examples:** explore classes, constructors, inheritance, getters and setters, method overriding, and polymorphism.
- **Runnable mini programs:** use simple utilities such as a calculator, interest calculator, and electricity bill example.
- **Shopping cart example:** add and remove items, display the cart, and calculate the updated total with `shopping.py`.
- **Job search data export:** the optional job search script collects listings and saves them as a CSV file.
- **Easy to experiment with:** run scripts individually and change their inputs or code to learn by doing.

## Installation

1. Install [Python 3](https://www.python.org/downloads/).
2. Get this repository on your computer and open a terminal in its folder.
3. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   On macOS or Linux, activate it with:

   ```bash
   source .venv/bin/activate
   ```

No additional packages are needed for the learning examples. To use the job search script, install its dependency:

```bash
python -m pip install python-jobspy
```

## Getting started

You’ll need Python 3. From the repository folder, run any script directly:

```bash
python hello.py
python calculator.py
```

Some scripts ask for input in the terminal. Start with a topic you’re curious about, read through its file, then run it and try changing the values.

### Job search example

`job_search.py` uses the [python-jobspy](https://github.com/Bunsly/JobSpy) package to search supported job sites and save results to `jobs.csv`. Install the package before running that script:

```bash
python -m pip install python-jobspy
python job_search.py
```

The search settings (such as role, location, and result count) are defined near the top of `job_search.py`. The script writes the returned results to `jobs.csv`.

### Vehicle polymorphism example

`polymorphism.py` demonstrates Object-Oriented Programming with an electric vehicle:

- `Car` stores a brand and model year.
- The `model` property validates that the year is not greater than 2026.
- `Electric_Car` inherits from `Car` and adds a battery capacity.
- The electric car overrides `start()` and calls the parent implementation with `super()`.
- A `try`/`except` block handles invalid model years without crashing the program.

Run the program and enter a brand name, model year, and battery capacity:

```bash
python polymorphism.py
```

### Shopping cart example

`shopping.py` demonstrates a simple shopping cart using the `Shopping_Cart` class. It stores item names and prices as tuples, lists the items currently in the cart, calculates the total price, accepts an item name from the user, and removes it if it exists. The displayed list and total are then updated based on the remaining items.

```bash
python shopping.py
```

## How to use this repository

- Browse the topic list and open the matching `.py` file.
- Run one script at a time; these are separate examples, not a single application.
- Experiment with the code and inputs to see how the output changes.

## Conclusion

This repository brings together approachable Python examples for learning by doing. Whether you’re practicing the basics or exploring a small utility, each script offers a place to start, experiment, and build confidence with Python.
