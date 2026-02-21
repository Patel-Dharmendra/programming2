# # n = int(input("Enter Number : "))    #type casting

# # if(n%2==0):
# #     print(n,"Number is Even")
# # else:
# #     print(n,"Number is odd")


# lader if else
# n1 = int(input("Enter Number 1 :"))
# n2 = int(input("Enter Number 2 :"))
# if(n1>n2):
#     print(n1,"is Grested")
# elif(n1==n2):
#     print("Both are same")
# else:
#     print(n2,"is Grested")


# age= int(input("Enter Number : "))
# if(age<0):
#  print("please Enter a Valid age")
# elif(age>100):
#  print("Invalied Age")
# elif(age>=18):
#  print("Eligable for vote")
# else:
#  print("Not Aligable for vote")

# //nested if else

n1 = int(input("Enter Number 1 : "))
n2 = int(input("Enter Number 2 : "))
n3 = int(input("Enter Number 3 : "))

if(n1>n2):
    if(n1>n3):
        Print(n1,"is Grested")
    else:
        print(n3,"is Grested")
else:
    if(n2>n3):
        print(n2,"is Grested")
    else:
        print(n3,"is Grested")