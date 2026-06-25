#super keyword- follows the mro 


class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    
    def fun1(self):
        print("This is a parent method")



class Programmer(Employee):
    def __init__(self,name,id,lang,exp):
        self.name=name
        self.id=id
        self.lang=lang
        self.exp=exp
    #here super keyword is used to the parent class method inside the child class method
    def fun2(self):
        super().fun1()
        print("This a child method")

print(Programmer.mro())

#now using super keyword to initialise child object
class Programmer2(Employee):
    def __init__(self,name,id,lang,company):
        super().__init__(name,id)
        self.lang=lang
   
        self.company=company



a=Employee("Ardon",100)
b=Programmer("Josh",200,"Python",3)

b.fun2()

c=Programmer2("Ak",300,"C++","Google")

print(c.name,c.id,c.lang,c.company)
print(dir(c))
print(Programmer.mro())

