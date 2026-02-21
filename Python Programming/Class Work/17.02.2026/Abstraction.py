from abc import ABC

class Employer (ABC):
    def salary(self):
        pass

class Employer1 (Employer):
    def salary(self):
        return 5000
    
class Employer2 (Employer):
    def salary(self):
        return 3000

class Employer3 (Employer):
    def salary(self):
        return 4000

obj = Employer1()
print("Salary is :",obj.salary())
obj1 = Employer2()
print("Salary is :",obj1.salary())
obj2 = Employer3()
print("Salary is :",obj2.salary())
