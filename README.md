Student Grade Calculator

Week 2 – Python Programming

Project Overview

This project is a simple Python program that calculates a student’s grade based on marks entered by the user. It demonstrates decision-making, loops, and functions in Python. The program validates input, assigns grades using predefined rules, and displays encouraging messages.

Objectives

Use if-elif-else statements for grading logic

Apply while loops for input validation

Create and use functions

Handle incorrect user input gracefully

Grading Logic
Marks	Grade
90–100	A
80–89	B
70–79	C
60–69	D
0–59	F
Setup Instructions

Install Python 3 from https://www.python.org

Verify installation using:

python --version


Run the program:

python grade_calculator.py

Code Structure
student-grade-calculator/
├── README.md
├── grade_calculator.py
├── test_cases.txt
└── screenshots/

Technical Details

Function Used: calculate_grade(marks)

Logic: Sequential execution with conditional checks

Validation: Marks accepted only between 0 and 100 using a while loop

Data Used: Variables and strings

Testing Evidence

Test Case 1
Input: Marks = 85
Output: Grade B

Test Case 2
Input: Marks = 92
Output: Grade A

Test Case 3 (Invalid Input)
Input: Marks = 120
Output: Error message and re-entry prompt

What I Learned

I learned how to use conditional statements, loops, and functions in Python to build a real-life application. This project improved my understanding of program flow, input validation, and writing structured, readable