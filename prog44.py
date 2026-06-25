#Inheritance

class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def show(self):
        print(f"The name is {self.name} and id is {self.id}")


class Programmer(Employee):
    def showlanguage(self):
        print("The language is python")
      

a=Employee("Ardon",30)
b=Programmer("John",10)
b.show()
a.show()
b.showlanguage()