n=int(input("Enter Number Of Student : "))
for i in range (1,n+1):
    name = input("Enter Name  : ")

    a=int(input("Enter Marks of Maths : "))
    b=int(input("Enter marks of Physics : "))
    c=int(input("Enter marks of Chemistry : "))
    d=int(input("Enter marks of English : "))
    e=int(input("Enter marks of Hindi : "))

    print("Total= ",a+b+c+d+e)
    print("Average= ",a+b+c+d+e/5)
    
    print(f"Percentage=  {a+b+c+d+e/500*100}%" )
    








