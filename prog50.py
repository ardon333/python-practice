#dir() method- returns a list of all attributes and method

list1=[1,2,3]
print(dir(list1))


#__dict__ method- 
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        self.version=1
        self.country="US"
        self.city="NYC"


a=Person("Ardon",23)

b=a.__dict__
print(b)
print(type(b))

#help()method- get help documents of an object

# print(help(Person))