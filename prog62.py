#function caching-memoization 
"""
stores function valeus for certain variable in one program run


"""

from functools import lru_cache
import time

@lru_cache(maxsize=None)
def fun(x):
    time.sleep(5)
    return x*10


#this will store values for 1,2,3,4 in the cache and directly printthem
print(fun(1))
print(fun(2))
print(fun(3))
print(fun(4))
print(fun(1))
print(fun(2))
print(fun(3))
print(fun(4))