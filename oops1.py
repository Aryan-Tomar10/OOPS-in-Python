# Position, name, age, level, salary
se1 = ["Software Engineer", "Max", 20, "Junior", 5000]
se2 = ["Software Engineer", "Lisa", 25, "Senior", 7000]

#class 
# class SoftwareEngineer:
#     pass

#Instance of a class
# se1 = SoftwareEngineer()
# se2 = SoftwareEngineer()


#class 
class SoftwareEngineer:
    #class attributes
    alias = "Keyboard Magician"

    def __init__(self,name, age, level, salary):
        # instance attributes
        self.name = name
        self.age = age
        self.level = level
        self.salary = salary

    

#Instance of a class
se1 = SoftwareEngineer("Software Engineer", 20, "Junior", 5000)
print(se1.name, se1.age)
se2 = SoftwareEngineer("Software Engineer", 25, "Senior", 7000)
print(se2.alias, se2.name)