list1=[10,20,30,40,50,60]
#list indexing and slicing
print(list1[2])
print(list1[3])
print(list1[-1])
print(list1[:])
print(list1[2:5])
#jump index
print(list1[::4])
print(list1[1::3])

#to check if an elements is present
if 30 in list1:
    print("Yes")
else:
    print("no")


#list comprhrension

list2=[i*i for i in range(0,6)]
list3=[i for i in range(10) if i%2==0]
print(list2)
print(list3)