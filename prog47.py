#class and instance varaibles


class Employee:
    company_name="Apple"
    def __init__(self,name):
        self.name=name
        self.salary=1000


    def showdetails(self):
        print(f"The name of the employee is {self.name} and earns {self.salary} and company name is {self.company_name}")


a=Employee("Ardon")
a.salary=10000
a.company_name="Google"#this will create another instance variable called company name inside the object a and will use that


b=Employee("Josh")
b.salary=4000



a.showdetails()
b.showdetails()
print(Employee.company_name)
