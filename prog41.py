#constructor
"""
parameterized- when the constructor accepts arguments along with self
default constructor- only argument self

"""
class Person:

    #dunder method, constructor, self is passed automatically
    def __init__(self,n,o):
        print("Hey im a person")
        self.name=n
        self.occupation=o

    def info(self):
        print(f"{self.name} is a {self.occupation}")




a=Person("Ardon","SDE") 
b=Person("Pranav","Data anaylst")

a.info()
b.info()



class Person2:
    def __init__(self):
        self.name="xxxxx"
        self.occupation="xxxx"
        self.age=100

    def info(self):
        print(f"{self.name} is , works in {self.occupation}, age is {self.age}")

aa=Person2()
aa.info()