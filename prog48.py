#class methods- to change class variables directly


class Employee:
    company="Apple" #class variable
    def __init__(self,name):
        self.name=name
    def show(self):
        print(f"The name is {self.name}")

    #here self is passed asthe object calling it 
    def changeCompany(self,newcompany):
        self.company=newcompany

    #here self is passed as the class now self is basically class
    @classmethod
    def changeCompany2(self,newcompany):
        self.company=newcompany

    

a=Employee("Ardon")
a.show()

a.changeCompany("Google") #this will create an instance variable under a and assign that company name
print(a.company)
print(Employee.company)


a.changeCompany2("Tesla")
print(a.company)
print(Employee.company)