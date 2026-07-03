# def printNTo1(n,i):
#     if i < 0: 
#         return

#     print(i)

#     printNTo1(n,i-1)

# n = int(input("enter count:"))
# i = int(input("enter last point:"))

# printNTo1(n,i)

# in bactracking

def printNTo1(n,i):
    if i>n:
        return
    
    printNTo1(n,i+1)
    print(i)


n = int(input("enter count:"))
i = int(input("enter start point:"))

printNTo1(n,i)