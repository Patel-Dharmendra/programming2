# l=[]
# ev=[]
# od=[]
# for i in range (1,31):
#     l.append(i)
#     if i%2==0:
#         ev.append(i)
#     else:
#         od.append(i)

# print(l)
# print(ev)
# print(od)    



# n=int(input("Enter Lenght of List :"))
# l1 = []
# for i in range (1,n+1):
#     n1=int(input("Enter Number :"))

#     l1.append(n1)

# print(l1)


# l=[56,24,16,12,56,24]
# uni=[]
# dup=[]
# for i in l:
#     if i not in uni:
#         uni.append(i)
#     else:
#         dup.append(i)
# print(uni)
# print(dup)

l=[64,27,32,61,43,28]

l.sort()
print(l[::-1])
print("smallest number :" , l[0])
print("Largest :",l[-1])
print("Second Largest :",)