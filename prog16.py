# tuple methods

# to add modiify and delete elements from a tuple you need to convert it to a list

tup1=(10,20,30,40,50)


list1=list(tup1)
list1.append(300)
list1.append(400)
list1.pop(2)

tup1=tuple(list1)

print(tup1)

#there are some things you can do in tuple

tup2=(10,20,30)
tup3=(100,200,300)
tup4=tup2+tup3
print(tup4)

print(tup4.index(100)) #if not found value error

#you can also put start and end index 
temp=(1,2,3,4,3,4,5,6,3,10,20)
print(temp.index(4,5,9)) # element,start,end

