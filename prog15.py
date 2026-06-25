'''
tuples are immutable , cant be changed, 
'''

tup=(1,3,5,9,"green",True)
tup2=(1,) # when theres one value you need to put a comma


print(type(tup))
print(tup2)
print(len(tup))
print(tup[3:5])

#slicing of tuples return a new tuple
tup3=tup[1:4]
print(tup3)