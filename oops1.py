# Position, name, age, level, salary
se1 = ["Software Engineer", "Max", 20, "Junior", 5000]
se2 = ["Software Engineer", "Lisa", 25, "Senior", 7000]
d1 = ["Designer", "Philipp"]

#class 
class SoftwareEngineer:
    pass

# Instance of a class
se1 = SoftwareEngineer()
se2 = SoftwareEngineer()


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

    #instance Method
    def code(self):
        print(f"{self.name} is writing code...")

    def code_in_language(self,language):
        print(f"{self.name} is writing code {language}...")

    def information(self):
        information = f"name = {self.name}, age = {self.age}, level = {self.level}"
        return information

    # dunder method
    def __str__(self):
        information = f"name = {self.name}, age = {self.age}, level = {self.level}"
        return information

    def __eq__(self,other):
        return self.name == other.name and self.age == other.age

    @staticmethod
    def entry_salary(age):
        if age<25:
            return 5000        
        if age<30:
            return 7000
        return 9000

    

#Instance of a class
se1 = SoftwareEngineer("Aryan", 20, "Junior", 5000)
# print(se1.name, se1.age)
se1.code()
se1.code_in_language("Python")
print(se1.information())
se2 = SoftwareEngineer("Saloni", 25, "Senior", 7000)
# print(se2.alias, se2.name)
se2.code()
se2.code_in_language("C++")
print(se2.information())
print(se1)

print(se1 == se2)

print(se1.entry_salary(24)) # it is working because of decorator
print(SoftwareEngineer.entry_salary(35))

# recap:
# instance method(self)
# can take arguments and can return values
# special "dunder" method(__str__ and __eq__)
# how to use "@staticmethod" on the whole class