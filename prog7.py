#if else statements

num=int(input("Enter your number : "))
print(num)
if(num>10):
    print("Number is greater than 10")
elif(num>=0 and num<=10):
    if(num>=5 and num<=10):
        print("Number is between 5 and 10")
    if(num>=0 and num<=5):
        print("Number is between 0 and 5")
else:
    print("Number is less than 0")

