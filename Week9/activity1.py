class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.marks = []

    def add_mark(self, mark):
        self.marks.append(mark)

    def average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks) / len(self.marks)


# Create two student objects
student1 = Student("Alice", 101)
student2 = Student("Bob", 102)

# Add marks
student1.add_mark(80)
student1.add_mark(90)
student1.add_mark(70)

student2.add_mark(60)
student2.add_mark(75)
student2.add_mark(85)

# Print averages
print(student1.name, "average:", student1.average())
print(student2.name, "average:", student2.average())