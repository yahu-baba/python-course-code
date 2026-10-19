# class Student:
#    def __init__(self, name, age, course):
#       self.name = name
#       self.age = age
#       self.course = course

#    def __repr__(self):
#       return f"Student(name={self.name}, age={self.age}, course='{self.course}')"


# student = Student("Rahul", 20, "Python")

# print(student)





# from dataclasses import dataclass

# @dataclass
# class Student:
#    name : str
#    age: int
#    course: str

# student = Student("Rahul", 20, "Python")
# student2 = Student("Rahul", 20, "Python")

# print(student == student2)

# print(student)
# print(student.name)
# print(student.age)
# print(student.course)




# @dataclass
# class Student:
#    name : str
#    age: int = 18
#    course: str = "Python"

# s1 = Student("Rahul", 22)

# print(s1)




# @dataclass
# class Rectangle:
#    width: float
#    height: float

#    def area(self):
#       return self.width * self.height

#    def perimeter(self):
#       return 2 * (self.width + self.height)   

# r = Rectangle(10,5)

# print(r.area())
# print(r.perimeter())


# from dataclasses import dataclass, field

# @dataclass
# class Student:
#    name : str
#    age: int = 18
#    skills: list = field(default_factory=list)

# s1 = Student("Rahul", 22)
# s2 = Student("Amit", 21)

# s1.skills.append("Python")
# s1.skills.append("PHP")


# s2.skills.append("PHP")

# print(s1)
# print(s2)


# from dataclasses import dataclass, field

# @dataclass(order=True)
# class Student:
#    name : str
#    marks: int
#    # marks: int = field(repr=False, compare=False)
#    # grade: str = ""

#    # def __post_init__(self):
#    #    if self.marks >= 90:
#    #       self.grade = "A"
#    #    elif self.marks >= 75:
#    #       self.grade = "B"
#    #    elif self.marks >= 60:
#    #       self.grade = "C" 
#    #    else:
#    #        self.grade = "D"                 

# s1 = Student("Rahul", 60)
# s2 = Student("Rahul", 60)

# print(s1)
# print(s1.marks)

# print(s1 == s2)
# print(s1 <= s2)





# from dataclasses import dataclass

# @dataclass(slots=True)
# class Student:
#    name : str
#    marks: int
                

# s1 = Student("Rahul", 60)

# s1.city = "Goa"




# from dataclasses import dataclass

# @dataclass(frozen=True)
# class Point:
#    x: int
#    y: int

# p = Point(10, 20)   

# print(p)

# p.x = 50





# from dataclasses import dataclass, field

# @dataclass
# class Product:
#    name:str
#    price: float = field(kw_only=True)
#    tax: float = field(init=False)

#    def __post_init__(self):
#       self.tax = self.price * 0.18

# p = Product("Laptop", price =100000)      

# print(p)