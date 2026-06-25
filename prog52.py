#dunder methods

class Employee:
    name="Harry"
    age=25
    

    def __len__(self):
        i=0
        for c in self.name:
            i=i+1
        return i
    
    def __str__(self):
        return f"{self.name},{self.age}"

    #fallabck if __str__ is not present
    def __repr__(self):
        return f"{self.name},{self.age}"
    
 

e=Employee()
print(e.name)
print(len(e))
print(e)
