#regualar expressions

"""
findall- Returns a list containing all matches
search-	Returns a Match object if there is a match anywhere in the string
split-	Returns a list where the string has been split at each match
sub	-Replaces one or many matches with a string

https://www.w3schools.com/python/python_regex.asp


"""

import re

str=r"hello world"
str2=r"the time now is 07:30 pm"
str3=r"the time now is 11:10 pm"


x=re.findall("^hello.*world$",str)
y=re.findall("he..o",str)
z=re.findall("[a-o]",str)
a=re.findall("[0-9][0-9]",str2)
c=re.split("[0-9][0-9]",str2) #splits the array at the find
b=re.search("[0-9][0-9]",str2) #returns a match object for the first occurance
d=re.sub("[0-9][0-9]","00",str3) #replaces that match with whats given

str4="Im coding in the language of python"
# reg=re.split("\s",str4)
# print(reg)
print(x)
print(y)
print(z)
print(a)
print(b.start()) #start will give the position of the first match
print(c)
print(d)