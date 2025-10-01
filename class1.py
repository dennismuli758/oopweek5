# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!

class Student:
    def __init__(self, name, age, major):
        self.name = name
        self.age = age
        self.major = major

    def study(self, subject):
        return f"{self.name} is studying {subject}."

    def introduce(self):
        return f"Hello, my name is {self.name}, I am {self.age} years old and I major in {self.major}."
    
   # Use constructors to initialize each object with unique values.
   # Add an inheritance layer to explore polymorphism or encapsulation.

class GraduateStudent(Student):
    def __init__(self, name, age, major, thesis_topic):
        super().__init__(name, age, major)
        self.thesis_topic = thesis_topic

    def introduce(self):
        base_introduction = super().introduce()
        return f"{base_introduction} My thesis topic is {self.thesis_topic}."
    
# Create instances of the classes and demonstrate their functionality.
student1 = Student("Alice", 20, "Computer Science")
student2 = GraduateStudent("Bob", 24, "Physics", "Quantum Mechanics")
print(student1.introduce())
print(student1.study("Data Structures"))
print(student2.introduce())


