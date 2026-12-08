# Polymorphism

class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def work(self):
        print(f"{self.name} is working...")

class SoftwareEngineer(Employee):
    def __init__(self, name, age, salary, level):
        super().__init__(name, age, salary)
        self.level = level

    def work(self):
        print(f"{self.name} is coding...")

    def debug(self):
        print(f"{self.name} is debugging...")

class Designer(Employee):
    def work(self):
        print(f"{self.name} is designing...")

    def draw(self):
        print(f"{self.name} is drawing...")

employees = [SoftwareEngineer("Aryan","23",6000,"Junior"),
             SoftwareEngineer("Saloni","23",7000,"Senior"),
             Designer("Vanya","25",9000)]

def motivate_empoyees(employees):
    for employee in employees:
        employee.work()
motivate_empoyees(employees)