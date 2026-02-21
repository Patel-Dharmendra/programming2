d = {1:"hello",2:"Hello1",3:"Python"}

print(d.get(1)) #key se value Show karta hai

print(d.items()) #Pura key & value dekhne ke liye

print(d.values()) #only Value show karta hai

print(d.keys()) #only key Show karta hai

d.update({4:"Java",5:"php"}) #Key and value add karta hai
print(d)

d.pop(2) #Key Number se Delete karta hai 
print(d)

d.popitem() #last key and Value Delete karta hai
print(d)
