#split and join

#joining iterables list then tuples
t = ("Learn", "Python", "Fast")
res = "-".join(t)
print(res)


#sets
s = {"Python", "is", "fun"}
res = " ".join(s)
print(res)


#for dictionaries by default joins keys only
d = {"Geek": 1, "for": 2, "Geeks": 3}
res = "_".join(d)
print(res)


