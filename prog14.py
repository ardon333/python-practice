#list functions
#append,pop,count,index,sort,sort(reverse=True),reverse,extend,+,insert(pos,element)
#append()- add elements at the end of the list 
list1=[3,54,23,2,87,56]
list1.append(100)
list1.pop(2) #position not element
print(list1)

#sort()- to sort the list 
list1.sort()
list1.sort(reverse=True)
print(list1)


#reverse()- reverses the list the order of it
list2=[19,3,1,40,2,90]
list2.reverse()
print(list2)

#index()- returns the index of an element
list3=[10,20,30,40,50,20]
print(list3.index(40))

#count()- returns the count of that element in that list 
print(list3.count(20))

#copy()- creates a deep copy
list4=list3.copy()
list4[2]=2000
print(list3)
print(list4)


#insert(position, element)- insert a element at a given position in the list
list3.insert(4,800)
print(list3)



#extend()
list5=[1,2,3]
list6=[70,80,90]
# list5.extend(list6)
#if i dont want to change l
temp=list5+list6
print(temp)



