# l=[25,80,64,21,11]

# for i in range (0,len(l)):
#     for j in range (i+1,len(l)):
#         l[i],l[j]=l[j],l[i]

# print(l)


# left=0
# right=len(l)-1

# while(left<right):
#     l[left],l[right]=l[right],l[left]

#     left+=1
#     right-=1

# print(l)


#pilamdrom 

l=[1,2,3,2,1]

left=0
right=len(l)-1
ans="Yes"

while(left<right):
    if(l[left]==l[right]):
        left+=1
        right-=1
        continue
    else:
        ans="No"
        break
print(ans)