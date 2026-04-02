#student management
#manages student details
class Student:
    try:
        #constructor to  initialize all  the attributes of the student object
        def __init__(self,name,age,gender,Father_name,Mother_name,address,student_id):
            self.name = name
            self.age = age
            self.gender = gender
            self.Father_name = Father_name
            self.Mother_name = Mother_name
            self.address = address
            self.student_id = student_id

        def display(self): #display the details in string formate
            return  (f"Name: {self.name}\n"
                    f"Age : {self.age}\n"
                    f"Gender: {self.gender}\n "
                    f"FatherName: {self.Father_name}\n"
                    f"MotherName: {self.Mother_name}\n"
                    f"Student_ID: {self.student_id}\n"
                    f"Address: {self.address}\n")
        def to_dict(self): #to_dict()  method is used to convert the object into dictionary formate or json
            #to improve  the readability and more flexable to retrival of data.
            return {
                "name" :self.name,
                "age" :self.age,
                "gender" :self.gender,
                "Father_name" :self.Father_name,
                "Mother_name" :self.Mother_name,
                "Student_ID" :self.student_id,
                "Address" :self.address
            }
        @classmethod
        def from_dict(cls,data):
            return cls(
                data["name"],
                data["age"],
                data["gender"],
                data["Father_name"],
                data["Mother_name"],
                data["Student_ID"],
                data["Address"]
            )
    except TypeError:
        print("Class Name Not Found")






