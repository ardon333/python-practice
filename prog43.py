#getters and setters in python


class Employee:

    def __init__(self,first,last):
        self.first=first
        self.last=last

    @property
    def email(self):
        return f"{self.first}.{self.last}@email.com"
    

    @property
    def fullname(self):
        return f"{self.first} {self.last}"
    
    @fullname.setter
    def fullname(self,name):
        first,last=name.split(" ")
        self.first=first
        self.last=last




a=Employee("Ardon","Kotey")
a.fullname="John Kotey"
print(a.email)
print(a.fullname)


