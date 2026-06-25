
n=int(input())
set1=set(map(int,input().split(" ")))
m=int(input())

print("Input success")
for _ in range(0,run):
    cmd=input().split(" ")
    fun=cmd[0]
    value=int(cmd[1])
    
    
    set2=set(map(int,input().split(" ")))
    
    match fun:
        case "update":
            set1.update(set2)
        case "difference_update":
            set1.difference_update(set2)
        case "symmetric_difference_update":
            set1.symmetric_difference_update(set2)
        case "intersection_update":
            set1.intersection_update(set2)


print(sum(set1))