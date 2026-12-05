# polymorphism  and overloading

def sum(a,b):
    return a+b

def sum(a,b,c):
    return a+b+c

print(sum(1,2,3))
#print(sum(1,2)) # first function removed when i declared second one



# first solution (default parameters)

def sum(a,b,c=5):
    return a+b+c

print(sum(1,2))



#second solution => use decorators
from multipledispatch import dispatch

@dispatch(int,int)
def sum(a,b):
    return a+b

@dispatch(int,int,int)
def sum(a,b,c):
    return a+b+c

print(sum(1,2,3))
print(sum(4,5))





