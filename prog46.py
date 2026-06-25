#static method
"""these methods belong to the class rahter than instance
dont need self in the defnion, and dont have access to the instance of the class"""


class Math:
    def __init__(self,n):
        self.num=n

    def addToNum(self,x):
        self.num+=x


    #static method can be called by class or isntance
    @staticmethod
    def add(a,b):
        return a+b
    

a=Math(10)

a.addToNum(7)

print(a.num)
print(a.add(10,9))
print(Math.add(30,40))