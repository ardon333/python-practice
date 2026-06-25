#doc strings- these are strings that come just after the function definition telling what the function does

def square(s):
    '''This function takes a side value of square of'''
    print("this is doc string") #now it gives a none 
    print(s*s)

square(20)
print(square.__doc__) 