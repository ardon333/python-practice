#class methods as alterative consturctors

class Employee:

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    #used as an alternative constructor

    @classmethod
    def fromStr(self,string):
        return self(string.split("-")[0],string.split("-")[1])
    


a=Employee("Ardon",10000)
print(a.name)
print(a.salary)
      
      
b=Employee.fromStr("Josh-50000")
print(b.name)
print(b.salary)
