#operator overloading in python 
"""

+	__add__(self, other)
-	__sub__(self, other)
*	__mul__(self, other)
/	__truediv__(self, other)
//	__floordiv__(self, other)
%	__mod__(self, other)
**	__pow__(self, other)

<	__lt__(self, other)
>	__gt__(self, other)
<=	__le__(self, other)
>=	__ge__(self, other)
==	__eq__(self, other)
!=	__ne__(self, other)


-=	__isub__(self, other)
+=	__iadd__(self, other)
*=	__imul__(self, other)
/=	__itruediv__(self, other)
//=	__ifloordiv__(self, other)
%=	__imod__(self, other)
**=	__ipow__(self, other)




"""
class Vector:


    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k

    
    def show(self):
        print(f"{self.i}i + {self.j}j + {self.k}k")


    #operator overloading (__add__ for +)
    def __add__(self,other):
        return Vector(self.i+other.i,self.j+other.j,self.k+other.k)
    
    def __sub__(self,other):
        return Vector(self.i-other.i,self.j-other.j,self.k-other.k)


a=Vector(3,5,7)
b=Vector(7,2,4)

a.show()
b.show()

c=a+b
d=a-b
c.show()
d.show()