class SoftwareEngineer:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self._salary = None # attribute with double underscore(__) in the starting are private.
        self._num_bugs_solved = 0 # attribute with single underscore(_) in the starting are protected

    # getter
    def get_salary(self):
        return self._salary

    #setter
    # def set_salary(self,value):
    #     #check value, enforce constraints
    #     if value < 1000:
    #         self.__salary = 1000
    #     if value > 20000:
    #         self.__salary = 20000
    #     self.__salary = value

    def set_salary(self,base_value):
        #check value, enforce constraints
        self._salary = self._calculate_salary(base_value)

    def _calculate_salary(self,base_value):
        if self._num_bugs_solved < 10:
            return base_value
        if self._num_bugs_solved < 100:
            return base_value * 2
        return base_value * 3

    def code(self):
        self._num_bugs_solved += 1


se = SoftwareEngineer('max', 25)
print(se.name, se.age)

for i in range(70):
    se.code()
se.set_salary(6000)
print(se.get_salary())
print(se._num_bugs_solved)