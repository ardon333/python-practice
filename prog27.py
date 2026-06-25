
#raising custom errors
#this is done by the raise keyword

a=int(input("Enter number between 5 and 9 "))

if(a<5 or a>9):
    # raise Exception("ERORR!!")
    raise ValueError("Value is not between 5 and 9")


