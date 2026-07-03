def print_n_times(name,n):
    # base case
    if (n==0):
        return
    #logic
    print("sandeep")
    # recursive_call
    print_n_times(name,n-1)

name = input("enter name:")
n = int(input("enter count:"))

print_n_times(name,n)