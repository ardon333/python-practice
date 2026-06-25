#functions in python 

def isgreater(a,b):
    if(a>b):
        print("The first number is greater")
    else:
        print("The second number is greater")


isgreater(10,20)
isgreater(400,50)

#function arguments

#default arguments 
def average(a=10,b=5):
    average=(a+b)/2
    print("Average of two numbers : ", average)

average(9)


#keyword arguments- you can write them in any order
def printName(fname,mname,lname):
    print("Full name is ",fname,mname,lname)

printName(lname="Kotey",fname="Ardon",mname="John") # you can write them in any order 


#another way or writing it 

def average2(*numbers):
    print(type(numbers))
    print(numbers)
    sum=0

    for i in numbers:
        sum=sum+i
    
    print("Average is ", (sum)/len(numbers))

average2(1,2,3)

