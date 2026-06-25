#lambda functions

double= lambda x: x*x;
cube=lambda x:x*x*x;
avg=lambda x,y,z: (x+y+z)/3


print(double(20))
print(cube(10))
print(avg(1,2,3))


#can pass this lambda function inside a function also 

def fun(fx,value):
    return 55+ fx(value)


print(fun(double,10))
print(fun(cube,20))