#finaly keyword in python 
#this is always executed and even after a function returns 


# try:
#     list1=[10,20,30,40,50]
#     i=input("Enter the input number : ")
#     print("Element is : ",list1[i])

# except:
#     print("Error has occured")

# # but even if i just write the print statement after try and except it will executed 

# print("This is finally executed")

def function1():
    try:
        list1=[10,20,30,40,50]
        i=input("Enter the input number : ")
        print("Element is : ",list1[i])
        return 1

    except:
        print("Error has occured")
        return 0

    # print("this is always executed")

    finally:
        print("This is always executed") #now its always executed 


x=function1()
print(x)