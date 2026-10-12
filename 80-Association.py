# class Student:
#    def __init__(self, name):
#       self.name = name

# class Teacher:
#    def teach(self, student):
#       print(f"{self.name} is teaching {student.name}")      

# teacher = Teacher()      
# teacher.name = "Sanchit"

# student = Student("Amit")

# teacher.teach(student)




# class Student:
#    def __init__(self, name):
#       self.name = name

# class Teacher:
#    def __init__(self, name, student):
#       self.name = name
#       self.student = student

#    def teach(self):
#       print(f"{self.name} is teaching {self.student.name}")      

# student = Student("Amit")

# teacher = Teacher("Sanchit", student)  

# teacher.teach()





class Teacher:
   def __init__(self, name):
      self.name = name

   def teach(self, students):
      for student in students:
         print(f"{self.name} is teaching {student.name}")      

class Student:
   def __init__(self, name):
      self.name = name      

student1 = Student("Amit")
student2 = Student("Salman")
student3 = Student("Neha")

teacher = Teacher("Sanchit")  

students = [student1, student2, student3]

teacher.teach(students)