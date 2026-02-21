# #without para with return type

# def fun1():
#     a=int(input("ENter Number 1 :"))
#     b=int(input("Enter Number 2 :"))

#     return a+b

# print(fun1())


#with para with return type

def rev(n,rem=0,rev=0):
    while(n!=0):
        rem = n%10
        rev = rev*10+rem
        n//=10

    return rev

n=int(input("Enter Number :"))
print(rev(n))