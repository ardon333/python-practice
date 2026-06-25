#how import works in python

import math

#import only specific functions
#from math import sqrt , pi
 

#import everything
#from math import *

# as keyboard
#import math as m
#import tensorflow as tf
#from math import sqrt as s, pi as P

#dir math

from math import * #i can then directly use the function without specifying math.

print(ceil(5.2))
print(math.floor(4.66))
print(math.sqrt(25))
print(sqrt(9))


print(dir(math)) #prints all functions inside this module 



#importing my moduile i created ardon.py

#import ardon as ad

# print(ad.welcome())
# print(ad.ardon)


#directly use ther function and variables

from ardon import welcome,ardon

print(welcome())
print(ardon)