"""decorators- is a function that takes another function as an argument 
modifies the behaviours of that function"""

def add_sprinkles(fx):
    def wrapper():
        print("added sprinkles")
        fx() 
    
    return wrapper




@add_sprinkles
def get_icecream():
    print("Heres your ice cream")

get_icecream()

# #this is basically what a decorator does
# get_icecream=add_sprinkles(get_icecream)
# get_icecream()

 


 #decorator with arguments
# *args is for tuple, **kwargs is for key value basically dictoinary
def decorator(func):
    def wrapper(*args,**kwargs):
        print("This is an addition function")
        func(*args,**kwargs)
    
    return wrapper



@decorator
def add(a,b):
    print(f"The sum is {a+b}")



# add=decorator(add)
# add(10,4)
