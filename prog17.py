#f strings
 
letter="Hey my name is {0} and I'm from {1}"

country="US"
name="Ardon"

print(letter.format(name,country))


str=f"Hey my name is {name} and im from {country}"
print(str)

price=49.0999
str2=f"For only {price:.2f} dollars!"
print(str2)

print(f"{2*30}")