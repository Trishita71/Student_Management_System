import os
import json

class person:
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address = address
        
    def display_person_info(self):
        print(f"(Name: {self.name}, Age: {self.age}, Address: {self.address})")

class Student(person):
    def __init__(self,name,age,address,student_id,grades = None,courses = None):
        super().__init__(name,age,address)
        self.student_id = student_id
        self.grades = {}
        self.courses = []
    
    def add_grade(self,subject,grade):
        self.grades[subject] = grade
        print(f"Grade {grade} added for {self.name} in {subject}.")
   
    def enroll_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
        else:
            print(f"{self.name} is already enrolled in {course}")
   
    def display_student_info(self):
        print("Student Information: ")
        print(f"Name: {self.name}")
        print(f"ID: {self.student_id}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Enrolled courses: {' '.join(self.courses) if self.courses else 'No course..'}")
        print(f"Grades: {self.grades if self.grades else 'No Grade Yet'}")
        
class Course:
    def __init__(self,course_name,course_code,instructor,students = None):
        self.course_name = course_name
        self.course_code = course_code
        self.instructor = instructor
        self.students = []
       
    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)
        else:
            print(f"{student} already added.")
     
    def display_course_info(self):
        print("Course Information: ")
        print(f"Course Name: {self.course_name}")
        print(f"Code: {self.course_code}")
        print(f"Instructor: {self.instructor}")
        print(f"Enrolled Students: {' '.join(self.students) if self.students else 'No student enrolled'}")
        
students = {}
courses = {}

def add_new_student():    
    name = str(input("Enter Name: "))
    age = int(input("Enter Age: "))
    address = str(input("Enter Address: "))
    student_id = str(input("Enter Student ID: "))
    
    if student_id not in students:
        students[student_id] = Student(name,age,address,student_id)
        print(f"Student {name} (ID: {student_id}) added successfully")
    else:
        print("Student ID already exists.")

def add_new_course():
    course_name = str(input("Enter Course Name: "))
    course_code = str(input("Enter Course Code: "))
    instructor = str(input("Enter Instructor: "))

    if course_code not in courses:
        courses[course_code] = Course(course_name, course_code, instructor)
        print(f"Course {course_name} (Code: {course_code}) created with instructor {instructor}.")
    else:
        print("Course code already exists.")

def enroll_student_in_course():
    student_id = str(input("Student ID: "))
    course_code = str(input("Course Code: "))
    
    if student_id in students and course_code in courses:
        student = students[student_id]
        course = courses[course_code]
        course.add_student(student.name)
        student.enroll_course(course.course_name)
        print(f"Student {student.name} (ID: {student_id}) enrolled in {course.course_name} (Code: {course_code})")
    else:
        print("Student id and Course code are wrong")

def add_grade_for_student():
    student_id = str(input("Student ID: "))
    course_code = str(input("Course Code: "))
    grade = str(input("Grade: "))
    student = students[student_id]
    course = courses[course_code]

    if course.course_name in student.courses:
        student.add_grade(course.course_name, grade)
        update_grade = input("Do you want to update this grade?(y/n): ")
        if update_grade == 'y':
            up_grade = input("Update grade: ")
            student.add_grade(course.course_name, up_grade)
        else:
            print("No update.")
    else:
        print("Wrong Information.")
     
def student_details():
    student_id = str(input("Student ID: "))
    if student_id in students:
        student = students[student_id]
        student.display_student_info()
    else:
        print("Wrong Student ID.")

def course_details():
     course_code = str(input("Course Code: "))
     if course_code in courses:
         course = courses[course_code]
         course.display_course_info()
     else:
        print("Wrong Course Code.")

def save_data():
    data = {
        'students' : {},
        'courses' : {}
    }
    for student_id, student in students.items():
        data["students"][student_id] = {
            "name": student.name,
            "age": student.age,
            "address": student.address,
            "student_id": student.student_id,
            "grades": student.grades,
            "courses": student.courses,
        }
    for course_code, course in courses.items():
        data["courses"][course_code] = {
            "course_name": course.course_name,
            "course_code": course.course_code,
            "instructor": course.instructor,
            "students": course.students,
        }
    j = json.dumps(data, indent = 4)
    with open('New_file.json','w') as f:
        f.write(j)
    print("All student and course data saved successfully.")

def load_data():
    global students, courses
    with open('New_file.json', 'r') as f:
        data = f.read()
        data_py = json.loads(data)
    students.clear()
    courses.clear()
    for student_id, student_data in data_py['students'].items():
        student = Student(
            student_data['name'],
            student_data['age'],
            student_data['address'],
            student_data['student_id'],
        )
        student.grades = student_data['grades']
        student.courses = student_data['courses']
        students[student_id] = student
    
    for course_id, course_data in data_py['courses'].items():
        course = Course(
            course_data['course_name'],
            course_data['course_code'],
            course_data['instructor'],
        )
        course.students = course_data['students']
        courses[course_id] = course
    print("Data loaded successfully.")

def main():
    while(True):
        print("==== Student Management System ====")
        print("1. Add New Student")
        print("2. Add New Course")
        print("3. Enroll Student in Course")
        print("4. Add Grade for Student")
        print("5. Display Student Details")
        print("6. Display Course Details")
        print("7. Save Data to File")
        print("8. Load Data from File")
        print("0. Exit")

        try:
            choice = int(input("Select Option: "))

            if choice == 1:
                add_new_student()
            elif choice == 2:
                add_new_course()
            elif choice == 3:
                enroll_student_in_course()
            elif choice == 4:
                add_grade_for_student()
            elif choice == 5:
                student_details()
            elif choice == 6:
                course_details()
            elif choice == 7:
                save_data()
            elif choice == 8:
                load_data()
            elif choice == 0:
                print("Exiting Student Management System. Goodbye!")
                break
            else:
                print("Invalid Input.")
        except ValueError:
            print(f"Input must be on (0 to 8)")
        except Exception as e:
            print(f"Error is: {e}")
        
        rest = input("Do you want to continue(y/n): ").strip().lower()
        if rest == 'n':
            break
        else:
            os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":
    main()       

