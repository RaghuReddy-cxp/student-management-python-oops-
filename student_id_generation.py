#class to create  student ids dynamically
class IDGenerator:
    def __init__(self):
        self.classes = {
            "class1": "NARN451",
            "class2": "NARN452",
            "class3": "NARN453",
            "class4": "NARN454",
            "class5": "NARN455",
            "class6": "NARN456",
            "class7": "NARN457",
            "class8": "NARN458",
            "class9": "NARN459",
            "class10": "NARN4510"
        }
        self.teacher_id = "NARN6789"
    #dictionary  to initialize all classes with zero students with a counter attribute
        self.counter ={key : 0 for key in self.classes.keys()}
        self.teacher_id_counter = 0

    def id_generator(self ,class_name):
        try:
            if  class_name not in self.classes:
                raise KeyError("class name not found")
            prefix = self.classes[class_name]
            self.counter[class_name] += 1
            suffix = self.counter[class_name]
            student_id =  prefix + str(suffix)
            return student_id
        except Exception as e:
            print("Error:",e)

    def teacher_id_generator(self,teacher_name):
        try:
            if len(teacher_name) == 0:
                raise TypeError("teacher name cannot be empty")
            self.teacher_id_counter += 1
            prefix = self.teacher_id
            suffix = self.teacher_id_counter
            teacher_id = prefix + str(suffix)
            return teacher_id
        except Exception as e:
            print("Error:", e)




