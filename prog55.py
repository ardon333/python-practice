#types of inheritance

#super() is follow the mro and not the parent class wehn we say super() it says follow the next one in the mro of the current class
#single inheritance

class Shape:
    def __init__(self,x):
        self.x=x

    def show(self):
        print("Side is ",x)


    
class Square(Shape):
    def __init__(self,x,y):
        super().__init__(x)
        self.y=y

    def show(self):
        print("Sides are ",self.x,self.y)


print(Square.mro()),
s=Square(10,5)
s.show()


#mulitple inheritance- one child inherites more than one parent

class Employee:
    def __init__(self,name):
        self.name=name

    def show(self):
        print("Employee class")


class Dancer:
    def __init__(self,dance):
        self.dance=dance
    

    def show(self):
        print("Dance class")



class Mixed(Dancer,Employee):  #because employee is written first the method resolution order will have employee first so it will use that method when overridee
    def __init__(self,name,dance):
        self.name=name
        self.dance=dance



a=Mixed("Ardon","XYZ")
print(dir(Mixed))
a.show()
print(Mixed.mro())




#diamond problem of mulitple inheritance (also hybrid inheritance)
class Class1:
    def m(self):
        print("In Class1")

class Class2(Class1):
    def m(self):
        print("In Class2")
        super().m()

class Class3(Class1):
    def m(self):
        print("In Class3")
        super().m()

class Class4(Class2, Class3):
    def m(self):
        print("In Class4")   
        super().m()


print(Class4.mro())
obj = Class4()
obj.m()



#multilevel inheritance

print("\n\n\n")

class Grand:
    def show(self):
        print("Grandparent")

class Parent(Grand):
    def show(self):
        print("Parent")
        super().show()


class Child(Parent):
    def show(self):
        print("Child")
        super().show()


print(Child.mro())
c=Child()
c.show()