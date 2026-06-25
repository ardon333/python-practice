#map, filter and reduce

#map
def cube(x):
    return x*x*x


l=[1,2,3,4,5,6,7]

newl=list(map(cube,l))

newl2=list(map(lambda x: x*x,l))
print(newl)
print(newl2)

#filter(function,iterable) that function should return a boolean value
def filter_function(x):
    return x>4

newl=list(filter(filter_function,[3,5,2,1,6,7]))
print(newl)



#reduce- needs to be imported

from functools import reduce

l1=[10,20,30,40,50,60]

def mysum(x,y):
    return x+y

sum=reduce(mysum,l1)


print(sum)
