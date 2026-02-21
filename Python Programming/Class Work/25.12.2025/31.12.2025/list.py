l = [15,15.35,1,1,True,"Python","Programming"]

print(l)

l.append(20)              # add data at end of list
print(l)                  

l.clear()                 # clear the given list
print(l)

print(l.count(1))         # count the given value in the list

l.extend([20,30,40])      # add the multiple values in the given list
print(l)

print(l.index(15.35))     # print the index of the given value

l.insert(2,3)             # insert the value at the given index
print(l)

l.pop(3)                  # remove the value from the given index
print(l)

l.remove(15)              # remove the given value
print(l)

l.reverse()               # reverse the given list
print(l)

m=l.copy()                # copy the given list into another
print(m)