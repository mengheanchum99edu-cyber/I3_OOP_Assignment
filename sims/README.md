# Student Information Management System (SIMS)

A menu-driven console application written in Python using Object-Oriented Programming.
It manages students, courses, teachers and departments, records attendance and exam
scores, calculates GPA automatically, and prints performance reports. Data is saved in a
JSON file, so it is kept between runs.

## Features
- Register, update, delete, search and list students (sort by ID, name, age or GPA)
- Manage departments, teachers and courses (capacity, one teacher per course)
- Enrol and drop students (a full course or a duplicate enrolment is refused)
- Record three scores per course (assignment 20%, midterm 30%, final 50%) and attendance
- Automatic total, letter grade, credit-weighted GPA and academic result
- Reports: student report, course report, class ranking
- Save and load with a JSON file; a damaged or missing file never crashes the program
- Input validation everywhere: wrong input shows a message instead of an error

## Requirements
Python 3.10 or newer. Only the standard library is used.

## Run
```
python main.py                      # start the program
python create_sample_data.py        # (optional) make data/sample_data.json for a demo
python -m unittest discover -s tests -v   # run the tests
```
To try the sample data, copy `data/sample_data.json` to `data/sims_data.json`
before starting the program.

## Folder structure
```
main.py                  program entry point
models/                  BaseEntity, Person, Student, Teacher, Grade, Course, Department
services/                SIMSSystem (controller), GPACalculator, ReportGenerator
storage/                 FileManager (JSON save and load)
utils/                   exceptions, constants, Validator, algorithms, input helpers
ui/                      console menu (the only place that uses print and input)
tests/                   unit tests
data/ docs/              data files and documents
```

## Where each OOP concept is used
| Concept | Where |
|---|---|
| Class and object | Student, Course, Teacher, Grade, Department |
| Constructor | `__init__` in every class; Student calls `super().__init__` |
| Encapsulation | protected/private attributes, validated properties, private `__students` in Course |
| Inheritance | BaseEntity > Person > Student and Teacher |
| Polymorphism | `display_info()` is different in Student, Teacher, Course, Department |
| Abstraction | BaseEntity (abc) forces `display_info` and `to_dict` |
| Composition | Student holds Grade objects; SIMSSystem holds all collections |
| Methods | instance (`set_score`), class (`from_dict`), static (`score_to_grade_point`, Validator) |
| Exception handling | six custom exceptions; try/except in FileManager and the menu |
| File handling | JSON save and load |

## Algorithms
- Linear search (partial, case-insensitive name search): O(n)
- Bubble sort (sort by ID, name, age or GPA; ranking): O(n^2)

## Rules used
- Student ID `S0001`, teacher ID `T001`, department `CS`, course `CS101`
- Grade scale: A 85+, B+ 80, B 75, C+ 70, C 65, D+ 60, D 50, F below 50
- Attendance: Present and Late count as attended, Absent does not, Excused is ignored
- A score that was not entered is never treated as 0 (the total shows "Incomplete")

## Limits and future ideas
Single administrator, no login, console only. Future work: a GUI, a database,
semesters, prerequisites and a login system.

Author: _your name_ | Course: _course name_ | Lecturer: _lecturer_
