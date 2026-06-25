#set methods

s1={1,3,5,7,9}
s2={2,4,6,8}

#union() and update()

print(s1.union(s2))
#update basically is s1=s1.union(s2) updates s1 also
s1.update(s2)
print(s1)


#intersection and intersection_update()
s3={1,2,4,5}
s4={3,7,9,5}

print(s3.intersection(s4))

s3.intersection_update(s4)
print(s3)


#symmetric_difference() and symmetric_difference_update()
#difference() and difference_update()
#symmetric difference is a union b - a intersection b
#difference is a-b , elements of a minus the common elements
a={1,2,3,4,5}
b={3,4,5,6,7}
print(a.symmetric_difference(b))  #{1,2,6,7}
print(a.difference(b)) #{1,2}


c={"ardon","pranav","rohan","jay"}
d={"pranav","dhruv","arushi","jay"}

print(c.symmetric_difference(d))
print(c.difference(d))


#isdisjoint()-True if no sets have nothing in common
print(a.isdisjoint(b))


#issuperset() and issubset()
e={10,20,30,40,50}
f={30,40,50}

print(e.issuperset(f))
print(f.issubset(e))

#add() 
e.add(100)
e.add(500)

print(e)


#remove(element) and discard(element)- doees the same thing  but remove raises an error if that element is not there but discard doesnt do anything
# e.remove(700) 
e.discard(700)
print(e)

#pop() - pops any random value but you can access that
element=e.pop()
print(element)


#del- deletes the entire set
del f

#clear()- clears all element making it an empty set
a.clear()
print(a) 


#to check if an element is present or not 
if 30 in e:
    print("element is present")
else:
    print("element is not present")

