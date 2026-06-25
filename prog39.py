#is and ==


'''for constants, strings, immutables like tuples 
when a=3 it creates only one memory location so when i do is its the same meory location '''
a=3
b=3

print(a is b) #location in memory
print(a == b) #value


c=[1,2,3,4]
d=[1,2,3,4]
#both are different places in memory
print(c is d) #false
print (c == d)
