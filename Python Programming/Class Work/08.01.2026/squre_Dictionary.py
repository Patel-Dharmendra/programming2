
d= {}

for i in range (1,31):
    d[i]=i*i

print(d)


d1= {'p':800,'q':200,'r':100}
d2= {'p':100,'q':300}
d3 ={}

for i,j in d1.items():
    for k,l in d2.items():
        if i==k:
            d3[i]=j+1

print(d3)


# FIND THE FREQUENCY OF STRING

#pransant   p:1,r:1,a:2

s= input("Enter The name :")
d ={}

for i in S:
    if i in d:
        d[i]+=1
    else:
        d[i]=1

print(d)