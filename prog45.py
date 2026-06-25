#access specifiers-public private protected theres no such thing in python but theres a way to implement it

#public attributes
class Employee:
    def __init__(self,name,age,id):
        self.name=name
        self.age=age
        self.id=id


a=Employee("Ardon",23,333)
print(a.__dir__())
print(a.name,a.age,a.id)



#private attributes

class Employee2:
    def __init__(self,name,age,id):
        #these are private variables now cannot be accesed directled by object , only within the same class
        self.__name=name 
        self.__age=age
        self.__id=id


b=Employee2("John",50,100)

# print(b.__name) #cannot do this

#to access private members we need to do name mangling 
print(b.__dir__())
print(b._Employee2__name)
print(b._Employee2__age)



#protected attributes works same as public variables

class Employee3:
    def __init__(self,name,age,id):
        self._name=name
        self._age=age
        self._id=id


c=Employee3("Neelam",50,150)

print(c._name) #I can access this works just like public only private variables need name mangling

