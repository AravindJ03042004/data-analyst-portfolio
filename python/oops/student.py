class Employee:
    def work(self):
       print("Working")
class Manager(Employee):
    pass

m=Manager()
m.work()

class employee:
    def __init__(self,name):
       self.name=name
       self.__salary=20000
employee1=employee('kavin',)
employee1.__salary=80000
print(employee1.__salary)

class student:
    def __init__(self,name,mark):
        self.name=name
        self.__mark=0
student1=student('kavin','mark')
student1.__mark=70
print(student1.__mark)