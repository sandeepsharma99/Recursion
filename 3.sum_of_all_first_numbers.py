# Parameterized and functional method of recusrsion


# # Parameterized

# def sum_of_n_number(i,summ):
#     if(i<1):
#         print(summ)
#         return
#     sum_of_n_number(i-1,summ+i)

# sum_of_n_number(3,0)

# functional a

# def sum_of_n_number(n):
#     if n==0:
#         return 0
    
#     return n + sum_of_n_number(n-1)


# print(sum_of_n_number(4))

# factorial

def factorial(n):
    if(n==0):
        return 1
    return n * factorial(n-1)

print(factorial(4))