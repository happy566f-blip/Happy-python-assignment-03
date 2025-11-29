(A) Difference Between Method Overriding and Method Overloading
1. Method Overloading
Definition:
When multiple methods in the same class have the same name but different parameters (different type or number of arguments).
Key Points:
Happens within the same class.
Same method name, different parameters.
Used to increase readability and perform similar tasks in different ways.
Example (Python):
(Python does not support overloading directly, but we can simulate it.)
Python
class MathOperations:
    def add(self, a, b=0, c=0):
        return a + b + c

obj = MathOperations()
print(obj.add(10, 20))      # Output: 30
print(obj.add(5, 10, 15))   # Output: 30
print(obj.add(7))           # Output: 7
 Same method name add()
 Different number of arguments — method overloading
2. Method Overriding
Definition:
When a child class provides its own implementation of a method already defined in the parent class, with the same name and parameters.
Key Points:
Happens in inheritance.
Same method name, same parameters, different implementation.
Used to change behavior of the parent class method in child class.
Example (Python):
Python
class Animal:
    def sound(self):
        print("Animals make sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

obj = Dog()
obj.sound()    # Output: Dog barks
 sound() in child class overrides sound() of parent class — method overriding
 Summary Table
Feature
Method Overloading
Method Overriding
Where it occurs
Same class
Parent–child classes
Arguments
Must be different
Must be same
Purpose
To perform similar tasks differently
To change inherited method behavior
Relationship
No inheritance needed
Requires inheritance


Constructors in Python
What is a Constructor?
A constructor is a special method in a class that is automatically called when an object is created.
In Python, the constructor method is:

__init__()
 Role of a Constructor
Initialize object variables (attributes)
Allocate memory for the object
Set initial values for the object
Run setup code when an object is created
 Types of Constructors in Python
Python has 3 types of constructors:
1. Default Constructor
A constructor that does not take any parameters (except self).
 Example:
Python
class Student:
    def __init__(self):
        self.name = "Unknown"

obj = Student()
print(obj.name)   # Output: Unknown
2. Parameterized Constructor
A constructor that accepts arguments to initialize object attributes.
 Example:

Python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

obj = Student("Happy", 20)
print(obj.name)   # Output: Happy
print(obj.age)    # Output: 20
3. Non-Parameterized Constructor
A constructor that does not take extra parameters, but initializes fixed values.
(Technically same as default constructor but used differently.)
 Example:

Python
class Car:
    def __init__(self):
        self.brand = "Tata"
        self.model = "Nexon"

obj = Car()
print(obj.brand)   # Output: Tata
print(obj.model)   # Output: Nexon
 Complete Example Showing All Concepts

Python
class Employee:

    # Default / Non-parameterized constructor
    def __init__(self, name="Unknown", salary=0):
        self.name = name
        self.salary = salary

# Using default constructor
emp1 = Employee()
print(emp1.name)       # Unknown
print(emp1.salary)     # 0

# Using parameterized constructor
emp2 = Employee("Happy", 25000)
print(emp2.name)       # Happy
print(emp2.salary)     # 25000
Compile/Run time
Compile-time polymorphism
Runtime polymorphism
