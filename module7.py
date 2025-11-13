# Lesson 37 – Introduction to Python #
# Activity: Introduction to Repl.it
print("Hello, welcome to REPL.it!")
name = input("Enter your name: ")
print(f"Hi {name}, welcome to programming.")

# Activity: Even Odd Flowchart
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")

# Activity: Welcome to the world of Programming
print("Welcome to the world of Programming!")
for i in range(3):
    print("Let's start coding with Python.")

# Lesson 38 – Operators and Data Types #
# Activity: Data Types
x_int   = 10
x_float = 3.14
x_str   = "Hello"
x_bool  = True
print(type(x_int), type(x_float), type(x_str), type(x_bool))

# Activity: Python Operators
a, b = 15, 4
print("Addition:",         a + b)
print("Subtraction:",      a - b)
print("Multiplication:",   a * b)
print("Division:",         a / b)
print("Floor Division:",   a // b)
print("Modulus:",          a % b)

# Activity: String Operations
s1 = "Hello"
s2 = "World"
print(s1 + " " + s2)
print(s1 * 3)
print("Length of s2:", len(s2))
print("Uppercase s1:", s1.upper())

# Activity: Number Swap
a = int(input("Enter value for a: "))
b = int(input("Enter value for b: "))
print("Before swap: a =", a, " b =", b)
a, b = b, a
print("After swap:  a =", a, " b =", b)

# Lesson 39 – Conditional Statements and Date Time Module #
# Activity: Odd Even
n = int(input("Enter a number to check odd/even: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Activity: BMI Calculator
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in metres: "))
bmi = weight / (height ** 2)
print(f"Your BMI is {bmi:.2f}")
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")

# Activity: Double Check Number
num = float(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# Activity: Date Time Operations
import datetime
now = datetime.datetime.now()
print("Current date & time:", now)
print("Year:", now.year, "Month:", now.month, "Day:", now.day)

# ACP: Exam Eligibility
age   = int(input("Enter your age: "))
marks = float(input("Enter your marks out of 100: "))
if age >= 18 and marks >= 50:
    print("You are eligible for the exam")
else:
    print("You are NOT eligible for the exam")

# Lesson 40 – Loops #
# Activity: Table of 23
num = 23
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Activity: Star Pattern
n = int(input("Enter number of rows for star pattern: "))
for i in range(1, n + 1):
    print("* " * i)

# Activity: Natural Numbers Sum
n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += i
print(f"Sum of first {n} natural numbers = {total}")

# Activity: Prime Number
num = int(input("Enter a number to check prime: "))
if num <= 1:
    print(f"{num} is not prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print(f"{num} is not prime")
            break
    else:
        print(f"{num} is prime")

# ACP: Armstrong Number
num = int(input("Enter a number: "))
sum_of_cubes = 0
temp = num
while temp > 0:
    digit      = temp % 10
    sum_of_cubes += digit ** 3
    temp      //= 10
if sum_of_cubes == num:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is NOT an Armstrong number")

# Lesson 41 – Functions #
# Activity: Introduce Yourself
def introduce():
    name = input("Enter your name: ")
    age  = input("Enter your age: ")
    print(f"Hello, I am {name} and I am {age} years old.")
introduce()

# Activity: Factorial
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
num = int(input("Enter a number to compute factorial: "))
print(f"{num}! = {factorial(num)}")

# Activity: Calculator
def calculator():
    a  = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    b  = float(input("Enter second number: "))
    if   op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/" and b != 0:
        print(a / b)
    else:
        print("Invalid operator or division by zero.")
calculator()

# ACP: Fibonacci Series
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()
count = int(input("How many Fibonacci terms to print? "))
fibonacci(count)

# Lesson 42 – Introduction to Turtle #
# Activity: Square on a Canvas
import turtle
t = turtle.Turtle()
for _ in range(4):
    t.forward(100)
    t.left(90)
turtle.done()

# Activity: Star
import turtle
t = turtle.Turtle()
for _ in range(5):
    t.forward(150)
    t.right(144)
turtle.done()

# Activity: Rainbow Spiral
import turtle, colorsys
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
n = 50
h = 0.0
for i in range(n):
    color = colorsys.hsv_to_rgb(h, 1.0, 1.0)
    t.color(color)
    t.forward(i * 10)
    t.right(144)
    h += 1.0 / n
turtle.done()

# ACP: Fun with Shapes
import turtle
t = turtle.Turtle()
shapes = ["square", "circle", "triangle"]
for shape in shapes:
    if shape == "square":
        for _ in range(4):
            t.forward(100)
            t.left(90)
    elif shape == "circle":
        t.circle(50)
    elif shape == "triangle":
        for _ in range(3):
            t.forward(100)
            t.left(120)
    t.penup()
    t.forward(150)
    t.pendown()
turtle.done()
