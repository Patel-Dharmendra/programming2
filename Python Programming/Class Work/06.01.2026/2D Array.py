# l=[[15,56,23],[45,89,41]]

# for i in range (0,2):
#     for j in range(0,3):
#         print(l[i][j],end=" ")

#     print() 


#user 2D Array 
l=[]
a=int(input("Enter number of Row :"))
b=int(input("Enter number of coloum :"))

for i in range (0,a):
    l1=[]
    for j in range (0,b):
        n1=int(input("Enter the Row NUmber :"))
        l1.append(n1)

    l.append(l1)

print(l)