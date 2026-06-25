#enumerate function


marks=["ardon","pranav","dhruv","rohan","mihir"]

for index,mark in enumerate(marks,start=1): #enumerate returns a tuple so we unpack it by index,marks
    print(f"{index} -> {mark}")



for t in enumerate(marks):
    print(t,end=" ")
