#unpacking a list 

data = [1, 2, 3, 4, 5]
first, second, *rest = data

print(first)  # Output: 1
print(second) # Output: 2
print(rest)   # Output: [3, 4, 5]
print(*data)


#split and join

a="this is a string"
list1=a.split(" ")
print("-".join(list1))
#textwrap

import textwrap

string1="This is a long message from Tobias that needs to be wrapped"


wrapped=textwrap.fill(string1,width=10)
print(wrapped)


#taking input in a line

# n,m=input().split()

# n,m=map(int,input().split())


#itertools combinations

"""
>>> from itertools import combinations
>>> 
>>> print list(combinations('12345',2))
[('1', '2'), ('1', '3'), ('1', '4'), ('1', '5'), ('2', '3'), ('2', '4'), ('2', '5'), ('3', '4'), ('3', '5'), ('4', '5')]
>>> 
>>> A = [1,1,3,3,3]
>>> print list(combinations(A,4))
[(1, 1, 3, 3), (1, 1, 3, 3), (1, 1, 3, 3), (1, 3, 3, 3), (1, 3, 3, 3)]


"""




#zip function

print(list(zip([1,2,3,4,5,6],"Hacker"))) #[(1, 'H'), (2, 'a'), (3, 'c'), (4, 'k'), (5, 'e'), (6, 'r')]
print (list((zip([1,2,3,4,5,6],[0,9,8,7,6,5,4,3,2,1])))) #[(1, 0), (2, 9), (3, 8), (4, 7), (5, 6), (6, 5)]
print(list(zip("ardon","google")))

"""







"""


#sorting a nested list 

data = [
    [1, "Aria", 55000],
    [2, "Ben", 72000],
    [3, "Chloe", 68000]
]

data.sort(key=lambda x:x[2])

print(data)


#string to a lsit

string="avvvssss"

print(list(string))



# sort a dictionary by values

d = {'a': 2, 'b': 3, 'c': 1}

sorted_by_key = dict(sorted(d.items()))
print(sorted_by_key)

d = {'a': 2, 'b': 3, 'c': 1}

#by value
sorted_by_value = dict(sorted(d.items(), key=lambda x: x[1]))
print(sorted_by_value)