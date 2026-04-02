#file handling to store the data
import student_id_generation
import student
import json
class File_Handler:
    def __init__(self):
        self.filename = 'students.json'

    def save_data(self,data):
        try:
            with open(self.filename,'w') as f:
                json.dump(data,f, indent=4)
        except Exception as e:
            print("Error:",e)
    def append_data(self,data):
        try:
            with open(self.filename ,'a') as f:
                json.dump(data,f, indent =4)
        except Exception  as e:
            print("Error:",e)
    def load_data(self):
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
            return data
        except Exception as e:
            print("Error:",e)

