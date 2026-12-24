class Person:
    def __init__(self, fname, lname):
        self.firstName = fname
        self.lastName = lname
        
    def hello(self):
        print(f"Hello {self.firstName}")
        
class Student(Person):
    def __init__(self, fname, lname):
        super().__init__(fname, lname)  # Removed 'self'
        self.graduationYear = 2020
        
    def welcome(self):
        print(f"Welcome {self.firstName} in the batch of Year {self.graduationYear}")
        
s1 = Student("John", "Doe")
s1.hello()
s1.welcome()