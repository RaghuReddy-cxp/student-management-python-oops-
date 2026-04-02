from  student import *
from student_id_generation import *
from student_services import *
from filehandler import *
#main  function we can access the other classes and methods in this module by creating objects to that classes
if __name__ == "__main__":
    while True:
        print("Student management system".title().center(80,"-"))
        print("1. create a new student".title())
        print("2. update an existing student".title())
        print("3. delete an existing student".title())
        print("4. list all students".title())
        print("5. display one student".title())
        print("6. exit")

        choice = int(input("Enter your choice:"))
        student_service = Student_services()
        if  choice == 1:
            name = input("Enter student name:")
            age  = int(input("Enter student age:"))
            gender = input("Enter student gender:")
            Father_name = input("Enter Father_name:")
            Mother_name = input("Enter Mother name:")
            address = input("Enter address separated with ',': ")
            std = IDGenerator()
            student_standard = input("Enter the class of student he/she is studying:")
            class_name = std.id_generator(student_standard)
            student_service.add_student(name,age,gender,Father_name,Mother_name,address,class_name)
        elif choice == 2:
            student_id = input("Enter student id:")
            choice = input("Enter your choice:")
            student_service.update_student(student_id,choice)
        elif choice == 3:
            student_id = input("Enter student id:")
            student_service.delete_student(student_id)
        elif choice == 4:
            student_service.list_students()
        elif choice == 5:
            student_id = input("Enter student id:")
            student_service.display_student(student_id)
        elif choice == 6:
            print("exiting the management system")
            exit(0)
        else:
            print("Invalid choice")


