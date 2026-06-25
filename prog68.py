def merge_the_tools(string, k):
    sub_n=int(len(string)/k)
    start=0
    for i in range(sub_n):
        part=string[start:k]
        
        u=list(part)
        a=[]
        for i in range(len(u)):
            if u[i] not in a:
                a.append(u[i])
                 
        
        print("".join(a))
        
        start=k
        k=start+k
       

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)