class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student("Aman", 19)
print(s.name)
print(s.age)

Output

Aman
19



class Example:
    def __init__(self, a=None, b=None):
        print(a, b)

e1 = Example(5)
e2 = Example(15, 25)

Output

5 None
15 25