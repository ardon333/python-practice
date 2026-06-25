#dictionary methods 

dict1={
    1:100,
    2:200,
    3:300,
    4:400
}

dict2={
    5:500,
    6:600
}

#update()
dict1.update(dict2)
dict1.update({7:700})
dict1.update({8:800,9:900})

print(dict1)

#pop(key)- removes that key
#del works the same
#del dict1
dict1.pop(6)
del dict1[5]
print(dict1)


#popitem() - removes the last element
dict1.popitem()
print(dict1)

