#teacher details
import student
import student_id_generation
class Teacher():
    def __init__(self,name,age,gender,Father_name,Mother_name,teacher_id,address,qualification):
        self.name = name
        self.age = age
        self.gender = gender
        self.Father_name = Father_name
        self.Mother_name = Mother_name
        self.teacher_id = teacher_id
        self.address = address
        self.qualification = qualification
    def display(self):
        return (f"Name: {self.name}\n"
                f"Age : {self.age}\n"
                f"Gender: {self.gender}\n "
                f"FatherName: {self.Father_name}\n"
                f"MotherName: {self.Mother_name}\n"
                f"Teacher ID: {self.teacher_id}\n"
                f"Qualification: {self.qualification}\n"
                f"Address: {self.address}\n"
                )
    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "Father_name": self.Father_name,
            "Mother_name": self.Mother_name,
            "Teacher_ID": self.teacher_id,
            "Qualification": self.qualification,
            "Address": self.address
        }
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["name"],
            data["age"],
            data["gender"],
            data["Father_name"],
            data["Mother_name"],
            data["Teacher_ID"],
            data["Qualification"],
            data["Address"]
        )

