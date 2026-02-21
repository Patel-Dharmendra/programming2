# and : sari Condition must be True
# or : any one condition 

n1 = int(input("Enter Number 1 : "))
n2 = int(input("Enter Number 2 : "))
n3 = int(input("Enter Number 3 : "))

if n1>n2 and n1>n3:
    print(n1 , "is Grested ")
elif n2>n1 and n2>n3:
    print(n2, "Is Grested ")
else:
    print(n3, "Is Grested")