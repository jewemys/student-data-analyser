# Student Dataset Analyzer

## Overview

This project is a basic student dataset analyzer written in Python.

The program processes raw student data and provides useful statistics and insights such as:

* Average student grade
* Highest scoring student(s)
* Lowest scoring student(s)
* Email domain counts
* Average grade by email domain
* Student grade classifications

The project was built to practice core Python concepts including:

* Functions
* Dictionaries
* Lists
* Loops
* Conditional statements
* Data parsing and transformation

---

## Example Dataset

```python
students = [
    "Jeremy,gmail.com,72",
    "Alice,yahoo.com,85",
    "David,gmail.com,61",
    "Sarah,outlook.com,90",
    "Tom,gmail.com,58",
    "Jake,yahoo.com,77"
]
```

---

## Functions

### parse_students(students)

Converts raw student data into a structured format.

Example output:

```python
[
    {
        "name": "Jeremy",
        "domain": "gmail.com",
        "grade": 72
    }
]
```

---

### calculate_average(students)

Calculates the average grade across all students.

Returns:

```python
73.8
```

---

### find_highest_students(students)

Finds all students who achieved the highest grade.

Handles ties automatically.

Returns:

```python
[
    {
        "name": "Sarah",
        "domain": "outlook.com",
        "grade": 90
    }
]
```

---

### find_lowest_students(students)

Finds all students who achieved the lowest grade.

Handles ties automatically.

---

### count_domains(students)

Counts how many students belong to each email domain.

Example output:

```python
{
    "gmail.com": 3,
    "yahoo.com": 2,
    "outlook.com": 1
}
```

---

### average_grade_by_domain(students)

Calculates the average grade for each email domain.

Example output:

```python
{
    "gmail.com": 63.7,
    "yahoo.com": 81.0,
    "outlook.com": 90.0
}
```

---

### grade_bands(students)

Groups students into UK university grade classifications.

Grade boundaries:

* First: 70+
* 2:1: 60–69
* 2:2: 50–59
* Fail: Below 50

Returns a dictionary containing students grouped by classification.

---

## Skills Practiced

During this project I practiced:

* Data parsing
* Dictionary manipulation
* Aggregation and grouping
* Function design
* Working with nested data structures
* Writing scalable solutions
* Handling edge cases such as tied grades

---

## Future Improvements

Potential future improvements include:

* Reading data from CSV files
* Writing reports to files
* Error handling for invalid data
* More advanced statistics
* Command-line interaction
* Data visualization

---

## Author

Jeremy

First Python data processing project built while learning Python and preparing for future Machine Learning and AI studies.
