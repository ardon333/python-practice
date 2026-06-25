#json module


import json

#1 loads()- convert a json object to python

x =  '{ "name":"John", "age":30, "city":"New York"}'

x_dict=json.loads(x)


#2 dumps()- convert a python dict to a json string
"""
you can convert following types in python to json string
dict
list
tuple
string
int
float
True
False
None

"""

print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))
print(x_dict)


y = {
  "name": "John",
  "age": 30,
  "city": "New York"
}

json_object=json.dumps(y,indent=4,sort_keys=True)

print(json_object)



#json.load(jsonfile)- directly load a json file 
with open("ardon.json","r") as f:
    data=json.load(f)
print(data) #this directly converts and give a dict


#json.dump() to basically dump a dict in a json file

'''

dict1={
  age:23,
  "name":"ardon"
}
with open("first.json","w") as f:
    json.dump(dict1,f)

'''