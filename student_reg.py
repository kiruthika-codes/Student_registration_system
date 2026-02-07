# Student Registration Module

def register_student(student_id, name, course):
    if student_id <= 0:
        print("Invalid student ID")
        return
    
    print("Student ID:", student_id)
    print("Student Name:", name)
    print("Course:", course)
    print("Registration successful")


# Sample function call
register_student(101, "Arun", "Computer Science")
