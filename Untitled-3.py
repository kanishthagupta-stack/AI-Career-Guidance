class Person:
   def display(self):
      print("Person details")

class Student(Person):
   def display(self):
      super().display()
      print("Student details")      

s = Student()
s.display()      