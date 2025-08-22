
Saved_DATA = "students.txt"
students = {}

def load_data():
    f = open(Saved_DATA, "a")
    f.close()


    f = open(Saved_DATA, "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        clean_line = line.replace("Student ID: ", "").replace("Student Name: ", "").replace("Age: ", "").replace("Courses: ", "")
        parts = clean_line.strip().split(", ")   
        if len(parts) >= 4:
            ID, name, age, *courses = parts
            students[ID] = {
                "name": name,
                "age": int(age),
                "courses": tuple(courses)
            }


def menu():
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Save & Exit")



def save_data():
    f = open(Saved_DATA, "w")
    for ID, data in students.items():
        courses_str = ", ".join(data["courses"])
        f.write(
            f"Student ID: {ID}, "
            f"Student Name: {data['name']}, "
            f"Age: {data['age']}, "
            f"Courses: {courses_str}\n"
        )
    f.close()


def add_student(student_id, name, age, courses):
    if student_id in students:
        print(f"Student ID {student_id} already exists!")
    else:
        students[student_id] = {"name": name, "age": age, "courses": set(courses.split(","))}
        print(f"Added student {name} with ID {student_id}")
    
def view_all_students():
 if not students:
     print("No Students Found")
     return
 else:
      for ID,Data in students.items():
       print(f"ID: {ID}, Name: {Data['name']}, Age: {Data['age']}, Courses: {', '.join(Data['courses'])}")


def search_student(students_dict, student_id):
    student = students_dict.get(student_id)
    if student:
        print(f"ID: {student_id}, Details: {student.values()}")
    else:
        print(f"No student found with ID: {student_id}")
         
         
def update_student(student_id):
    if student_id not in students:
        print(f"No student found with ID: {student_id}")
        return
    print("What to update? 1. Name, 2. Age, 3. Add Course, 4. Remove Course")
    choice = input("Enter choice (1-4): ")
    if choice == "1":
        new_name = input("Enter new name: ")
        students[student_id]["name"] = new_name
    elif choice == "2":
        new_age = int(input("Enter new age: "))
        students[student_id]["age"] = new_age
    elif choice == "3":
        new_course = input("Enter course to add: ")
        students[student_id]["courses"].add(new_course)
    elif choice == "4":
        remove_course = input("Enter course to remove: ")
        students[student_id]["courses"].discard(remove_course)
    print("Student updated.")

def delete_student(student_id):
    if student_id in students:
        del students[student_id]
        print(f"Student with ID {student_id} deleted.")
    else:
        print(f"No student found with ID: {student_id}")
  

load_data()

while True:
    menu()
    choice = input("Enter your choice (1-6): ")
    if choice == "1":
        student_id = input("Enter student ID: ")
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        courses = input("Enter courses (comma separated): ")
        add_student(student_id, name, age, courses)
    elif choice == "2":
        view_all_students()
    elif choice == "3":
        student_id = input("Enter student ID to search: ")
        search_student(students, student_id)
    elif choice == "4":
        student_id = input("Enter student ID to update: ")
        update_student(student_id)
    elif choice == "5":
        student_id = input("Enter student ID to delete: ")
        delete_student(student_id)
    elif choice == "6":
        save_data()
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")



