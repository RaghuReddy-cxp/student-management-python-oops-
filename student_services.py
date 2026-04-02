#Student services
from student import *
from  student_id_generation import *
from  filehandler import *
class Student_services:
    def __init__(self):
        self.file = File_Handler()

    def add_student(self,name,age,gender,Father_name,Mother_name,address,student_id):
        try:
            students= Student(name,age,gender,Father_name,Mother_name,address,student_id)
            self.file.append_data(students.to_dict())
            print("Student created successfully")
        except Exception as e:
            print("Error:",e)
    def update_student(self,student_id,choice):
        try:
            students = []
            data = self.file.load_data()
            for std in data:
                students.append(std)
                if std['student_id'] == student_id:
                    if choice == 'name':
                        std['name'] = input("Enter new name:")
                    elif choice == 'age':
                        std['age'] = int(input("Enter new age:"))
                    elif choice == 'gender':
                        std['gender'] = input("Enter new gender:")
                    elif choice == 'Father_name':
                        std['Father_name'] = input("Enter new Father's name:")
                    elif choice == 'Mother_name':
                        std['Mother_name'] = input("Enter new Mother's name:")
                    else:
                        std['address'] = input("Enter new address:")
                else:
                    print(f"Student not found with  this id {student_id}")
            self.file.save_data(data)
            print("if we want to display the details once then  press 'y/n':")
            response = input().lower()
            if response == 'y':
                for std in students:
                    print(std)
            else:
                print("the student updated successfully")
        except Exception as e:
            print("Error:",e)

    def delete_student(self,student_id):
        try:
            students = []
            data = self.file.load_data()
            new_data = [s for s in  data if s['student_id'] != student_id]
            self.file.save_data(new_data)
            print("student deleted successfully")
        except Exception as e:
            print("Error:",e)
    def list_students(self):
        try:
            data = self.file.load_data()
            for std in data:
                print(data)
        except Exception as e:
            print("Error:",e)
    def display_student(self,student_id):
        try:
            data = self.file.load_data()
            for std in data:
                if std['student_id'] == student_id:
                    print(std)
                else:
                    print("student not found with  this id {}".format(student_id))
        except Exception as e:
            print("Error:",e)
