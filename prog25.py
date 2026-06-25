#exception handling

a=input("Enter your number : ")
print("Mulitplication table")

try:
    for i in range(1,11):
     print(f'{int(a)}*{i} = {int(a)*i}')

except Exception as e: #can write except : 
   print("sorry error occured")
   print("Error is :", e)

except ValueError:
   print("Value error has occured")

except IndexError:
   print("Index error has occured")

