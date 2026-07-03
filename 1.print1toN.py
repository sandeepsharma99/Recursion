def print1ToN(n,i):
    if i>n:
        return
    
    print(i)
    print1ToN(n,i+1)


n = int(input("enter count:"))
i = int(input("enter strating point:"))

print1ToN(10,1)