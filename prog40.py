#class and objects

class Person:
    name="Ardon"
    occupation="SDE"
    networth=10


    #any method that you write you have to pass self
    def info(self):
        print(f"{self.name} has an occupation of {self.occupation} with a net worth of {self.networth}")


a=Person()
a.name="Hello"
a.occupation="Data Scientist" 
a.networth=20  


b=Person()
b.name="World"
b.occupation="Data Analyst"
b.networth=25
a.info()
b.info()

