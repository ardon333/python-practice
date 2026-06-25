#method overriding in python

class Shape:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def area(self):
        return self.x*self.y
    
    def show(self):
        print("This is a shape class")


class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
        super().__init__(radius,radius)

    #method overiridng 1
    def area(self):
        return 3.14 * super().area()
    
    #method overiding 2
    def show(self):
        print("This is a circle class")



c=Circle(7)

print(c.area())
c.show()

 
