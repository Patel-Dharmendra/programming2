def aromstrong():
    n=int(input("Enter Number : "))
    rem=0
    result=0
    n1=n
    while(n!=0):
        rem=n%10
        result = result+rem*rem*rem
        n=n//10

    if(n1==result):
        print("This is aromstrong Number")
    else:
        print("Not Aromstrong Number")

print(aromstrong())
