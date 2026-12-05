def fact(n):
    if n<=1:
        return 1
    else:
        return n*fact(n-1)
print(fact(3))
# vanilla code
mul=1
# using for
# def fact(n):
#     for i in range(1,n):
#         mul*=n
#     return mul
# # using while
# def fact(n):
#     mul=1
#     while(n<=1):
#         mul*=n 
#     return mul
'''
why 1. imparative approach, declarative approach
why recursive
1. no headache of implementation
2. no headache of syntax or variable maintainance
3. memory storage 
4. this is called declarative approach
5. readability 
6. maintainace
7.the most important 3-4 question in exam , mostly easy category--> heavy weight 
'''
"""
Apporach to solve problem:
1. function 
2. go deeper
3. turn back

Approach to write problem 

1. declare name 
2. keep a stoping condition
3. place return as correct place

** priority no need to write 
** solve mcq output prediction 
"""