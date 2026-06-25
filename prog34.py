#local and global variables

x=10
print(f"Global x : {x}")

def fun():
    global x
    x=5
    print(f"this x is inside the function : {x}")
    
fun()
print(f"Global x : {x}")

