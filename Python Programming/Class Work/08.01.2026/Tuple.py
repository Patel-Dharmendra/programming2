t = (1,2,3,"hello" , "Python")

print(type(t))

print(t.count(1))
print(t.index(2))

l= list(t) # tuple ko list me convert kiya
print(l)

l.append(100)

t1 =tuple(l) #list se Tuple me COnvert Kiya
print(t1)