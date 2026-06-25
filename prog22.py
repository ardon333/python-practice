#dictonaries

dic={
    1:"Ardon",
    2:"Rohan",
    3:"Pranav",
    4:"Mihir",
    5:"Simran"
}

dic2={
    "name":"ardon",
    "age":23,
    "course":"cs"
}


print(dic)
print(type(dic))
print(dic2)
#accessing items of dictionary
print(dic[1]) #this will raise an error if that key is not present
print(dic.get(1)) #this will print None 


#accesssing keys and values and items
print(dic.keys())
print(dic.values())
print(dic.items())


for key in dic.keys():
    print(f"The key is {key}")


for key,value in dic.items():
    print(f"The key {key} corresponds to {value}")

