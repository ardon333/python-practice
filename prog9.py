#for loop

str="boulder"
for character in str:
    print(character,end=" ")

print()

list1=["Red","Orange","Blue","Yellow","Green"]
for x in list1:
    print(x)


for i in range(0,5):
    print(i,end=" ")
print()


for i in range(1,5):
    for j in range(0,i):
        print("*",end="")
    
    print()
    
    