# Step 1: Define a class named Car
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"


# Step 2: Create an object of the Car class
my_car = Car("Toyota", "Corolla", 2022)

# Step 3: Print the car details using the method
print(my_car.display_info())

# Try It: Laptop Class
class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand}, Processor: {self.processor}, RAM: {self.ram}"


# Create a Laptop object
my_laptop = Laptop("MacbookPro", "M2", "16GB")

# Display laptop specifications
print(my_laptop.get_specs())

# Exercise 2: Implementing Encapsulation
# Step 1: Define a class with private attributes
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance # Private attribute

    def deposit(self, amount):
        self.__balance += amount
        return f"New balance: ${self.__balance}"
    def get_balance(self):
        return f"Balance: ${self.__balance}"
    
# Step 2: Create an object and test encapsulation
account = BankAccount("Alice", 5000)

# Step 3: Deposit money and display the updated balance
print(account.deposit(1500))
print(account.get_balance())

class StudentRecord:
    def __init__(self):
        self.__grades = []

    def add_grade(self, grade):
        self.__grades.append(grade)

    def get_grades(self):
        return self.__grades

# Try it: Create a StudentRecord object
student = StudentRecord()

# Add several grades
student.add_grade(95)
student.add_grade(88)
student.add_grade(92)

# Display the grades
print("Grades:", student.get_grades())

# Exercise 3: Applying Inheritance
# Step 1: Define a base class
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."


# Step 2: Define a subclass that inherits from Person
class Student(Person):
    def introduce(self):
        return f"Hi, I'm {self.name}, and I'm a student."


# Step 3: Create objects and call methods
person = Person("Khaydi")
student = Student("Khadijah")

print(person.introduce())
print(student.introduce())

# Try It:
class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on."


class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} smartphone is booting."


# Create objects
device = Device("Generic Device")
smartphone = Smartphone("Samsung")

# Call the methods
print(device.power_on())
print(smartphone.power_on())

# Exercise 4: Utilizing Polymorphism
# Step 1: Define a base class
class Shape:
    def area(self):
        return "Calculating area..."


# Step 2: Define subclasses with their implementations
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Step 3: Create objects and call their methods
circle = Circle(5)
rectangle = Rectangle(4, 6)

print(f"Circle area: {circle.area()}")
print(f"Rectangle area: {rectangle.area()}")

# Try It:
class Device:
    def power_on(self):
        return "Device is powering on."


class Smartphone(Device):
    def power_on(self):
        return "Smartphone is booting."


class Laptop(Device):
    def power_on(self):
        return "Laptop is starting up."


# Function demonstrating polymorphism
def start_device(device):
    print(device.power_on())


# Create objects
smartphone = Smartphone()
laptop = Laptop()

# Start both devices
start_device(smartphone)
start_device(laptop)

# Exercise 5: Using Object-Oriented Libraries
# Step 1: Import the datetime module
import datetime
# Step 2: Create an object for the current date and time
current_time = datetime.datetime.now()
# Step 3: Print the formatted date and time
print("Current Date and Time:", current_time.strftime("%Y-%m-%d %H:%M:%S"))

# Try It:
import random
import os

# Generate a random floating-point number
random_number = random.random()
print("Random Number:", random_number)

# Display the operating system name
print("Operating System:", os.name)

# Exercise 6: Working with Class and Static Methods
# Step 1: Define a class with a static method
class MathOperations:
    @staticmethod
    def square(num):
        return num * num
    
# Step 2: Get user input
user_input = int(input("Enter a number to square: "))

# Step 3: Call the static method with user input
result = MathOperations.square(user_input)

# Step 4: Print the result
print("Square of", user_input, ":", result)

# Try It:
class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9/5) + 32


# Get user input
celsius = float(input("Enter temperature in Celsius: "))

# Convert temperature
fahrenheit = TemperatureConverter.celsius_to_fahrenheit(celsius)

# Display result
print(f"{celsius}°C is equal to {fahrenheit}°F")

# Exercise 7: Operator Overloading in Python

# Step 1: Define a class with overloaded operators
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __add__(self, other):
        return BankAccount(self.balance + other.balance)
# Step 2: Create account objects and add their balances

account1 = BankAccount(5000)
account2 = BankAccount(3000)
total_balance = account1 + account2 

# Step 3: Print the result
print(f"Total Balance: P{total_balance.balance}")

# Try It:
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def display(self):
        print(f"Vector: ({self.x}, {self.y})")

vector1 = Vector(5, 3)
vector2 = Vector(2, 1)

sum_vector = vector1 + vector2
difference_vector = vector1 - vector2

sum_vector.display()
difference_vector.display()

# Section 8: Abstract Classes and Methods

from abc import ABC, abstractmethod

# Step 1: Define an abstract class
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass

# Step 2: Define a subclass
class WashingMachine(Appliance):
    def turn_on(self):
        return "Washing machine is now running."

# Step 3: Create an object and call the method
wm = WashingMachine()
print(wm.turn_on())

# Exercise 9: MRO
# Step 1: Define multiple classes
class A:
    def show(self):
        return "Class A"

class B(A):
    def show(self):
        return "Class B"

class C(A):
    def show(self):
        return "Class C"

class D(B, C):
    pass

# Step 2: Create an object of class D and call the method
obj = D()
print(obj.show())

# Try It: Explore Method Resolution Order (MRO)
class ClassA:
    def show(self):
        print("Class A")

class ClassB(ClassA):
    def show(self):
        print("Class B")

class ClassC(ClassA):
    def show(self):
        print("Class C")

class ClassD(ClassB, ClassC):
    def show(self):
        print("Class D")

obj = ClassD()
obj.show()

print(ClassD.mro())
