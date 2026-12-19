
# Python Functions, Strings and Lists Assessment

## Project Overview

This project contains two Python programs developed for the Functions, Strings and Lists assessment.

The project demonstrates Python functions, string methods, lists, loops, conditions, input validation and calculations.

## 1. Student Result Card Generator

File: `result_card_generator.py`

### Description

This program generates a result card for one student.

It asks for:
- Student name
- Roll number
- Marks in five subjects

### Features

- Validates student name.
- Checks roll number using `isdigit()`.
- Validates marks between 0 and 100.
- Calculates total marks and percentage.
- Assigns grades automatically.
- If any subject has marks below 40, the student fails.
- Displays a formatted result card.

### Grade Criteria

| Percentage | Grade |
|---|---|
| 90 and above | A+ |
| 80-89 | A |
| 70-79 | B |
| 60-69 | C |
| 50-59 | D |
| Below 50 | Fail |

## 2. Class Marks Analyzer

File: `class_marks_analyzer.py`

### Description

This program analyzes the marks of an entire class.

### Features

- Takes the number of students.
- Stores names and marks in separate lists.
- Uses append() to add student information.
- Calculates class average.
- Finds highest and lowest marks.
- Identifies highest and lowest scorers.
- Counts passed and failed students.
- Displays students above class average.
- Sorts marks from highest to lowest.

## Python Concepts Used

- Variables
- input() and print()
- Functions using def
- Parameters and return
- String methods:
  - strip()
  - title()
  - isdigit()
- Lists
- append()
- len()
- sum()
- max()
- min()
- sorted()
- for loops
- while loops
- if, elif and else
- Arithmetic operators
- Exception handling
- f-strings

## How to Run Both Programs

### Requirements

- Python 3 installed
- VS Code or any Python editor

### Run Program 1

```bash
python result_card_generator.py
```

### Run Program 2

```bash
python class_marks_analyzer.py
```

## Sample Input and Output

### Task 1: Student Result Card Generator

Sample Input:

```text
Student Name: Ali Raza
Roll Number: 1025

English: 92
Mathematics: 88
Computer Science: 95
Physics: 84
Urdu: 90
```

Expected Output:

```text
Student Name : Ali Raza
Roll Number  : 1025
Total Marks  : 449.00
Maximum Marks: 500
Percentage   : 89.80%
Grade        : A
Result       : Pass
```

### Task 2: Class Marks Analyzer

Sample Input:

```text
Number of Students: 3

Ali: 80
Sara: 90
Hamza: 60
```

Expected Output:

```text
Total Students : 3
Class Average  : 76.67

Highest Marks  : 90.00
Highest Scorer : Sara

Lowest Marks   : 60.00
Lowest Scorer  : Hamza

Passed Students: 3
Failed Students: 0

Students Above Class Average:
Ali : 80.00
Sara : 90.00

Marks Sorted (Highest to Lowest):
90.00
80.00
60.00
```

## Unit Cases & Test Cases

### Task 1: Result Card Generator

| Test | Scenario | Expected Result | Test Result |
|---|---|---|---|
| R1 | All marks 90 | A+, Pass | Pass - Logic reviewed |
| R2 | All marks 80 | A, Pass | Pass - Logic reviewed |
| R3 | All marks 70 | B, Pass | Pass - Logic reviewed |
| R4 | All marks 60 | C, Pass | Pass - Logic reviewed |
| R5 | All marks 50 | D, Pass | Pass - Logic reviewed |
| R6 | One subject below 40 | Fail | Pass - Logic reviewed |
| R7 | Invalid roll number | Ask again | Pass - Validation reviewed |
| R8 | Marks below 0 or above 100 | Ask again | Pass - Validation reviewed |

### Task 2: Class Marks Analyzer

| Test | Scenario | Expected Result | Test Result |
|---|---|---|---|
| C1 | Marks 80, 90, 60 | Average 76.67 | Pass - Logic reviewed |
| C2 | Marks 50, 40, 100 | 2 passed, 1 failed | Pass - Logic reviewed |
| C3 | All marks equal | Show all tied students | Pass - Logic reviewed |
| C4 | Marks below 0 | Ask again | Pass - Validation reviewed |
| C5 | Marks above 100 | Ask again | Pass - Validation reviewed |
| C6 | Non-numeric marks | Ask again | Pass - Validation reviewed |
| C7 | One student | Correct statistics | Pass - Logic reviewed |

**Note:** Test results above are based on code logic review and documented expected behavior, not an automated test execution.

## Author Details

- Name: Muhammad Arslan
- GitHub Username:[https://github.com/muhammadarslan1364-hash]
- Email: [muhammadarslan1364@gmail.com]
- Github Repository: [https://github.com/muhammadarslan1364-hash/python-functions-lists-assessment.git]
