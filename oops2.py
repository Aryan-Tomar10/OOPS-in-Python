#inherits
class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def work(self):
        print(f"{self.name} is working...")

class SoftwareEngineer(Employee):
    pass

class Designer(Employee):
    pass

se = SoftwareEngineer("Aryan","23")
print(se.name, se.age)
se.work()

d = Designer("Saloni","23")
print(d.name, d.age)
d.work()


# extend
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

    def debug(self):
        print(f"{self.name} is debugging...")

class Designer(Employee):
    def draw(self):
        print(f"{self.name} is drawing...")

se = SoftwareEngineer("Aryan","23",6000,"Junior")
# print(se.name, se.age,se.salary,se.level)
se.work()
se.debug()
# print(se.level)

d = Designer("Saloni","23",7000)
# print(d.name, d.age)
d.work()
d.draw()




# override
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

se = SoftwareEngineer("Aryan","23",6000,"Junior")
se.work()

d = Designer("Saloni","23",7000)
d.work()