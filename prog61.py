"""generators- stores values on the fly
When a generator function is called, it returns a generator object, which is an iterator.

The code inside the function is not executed yet, it is only compiled. 
The function only executes when you iterate over the generator.

The yield keyword is what makes a function a generator.

When yield is encountered, the function's state is saved, and the value is returned. 
The next time the generator is called, it continues from where it left off.
"""

def my_generator():
    yield 1
    yield 2
    yield 3


gen=my_generator()
print(gen) #generator object
print(next(gen))

def generator2():
    for i in range(100):
        yield i

gen2=generator2()
print(next(gen2))
print(next(gen2))
print(next(gen2))
