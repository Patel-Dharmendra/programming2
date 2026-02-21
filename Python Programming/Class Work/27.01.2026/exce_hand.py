# try:
#     n1 = int(input("Enter Number 1 :"))
#     n2 = int(input("Enter Number 2 :"))

#     print("Add : ",n1+n2)

# except ValueError as e :
#     print(e)

# else:
#     print("Try executed")

# finally:
#     print("Finally Executed")

# try:
#     n1 = int(input("Enter Number 1 :"))
#     n2 = int(input("Enter Number 2 :"))

#     print("Division : ",n1/n2)

# except ValueError as e :
#     print(e)

# except ZeroDivisionError as e:
#     print(e)


# try:
#     l = [36,34,21,16,18]
#     n = int(input("Enter Index :"))

#     print("Index Value is : ",l[n])

# except ValueError as e:
#     print(e)

# except IndexError as e:
#     print(e)


try:
    l = [36,34,21,16,18]
    n = int(input("Enter Index :"))

    print("Index Value is : ",l[n])

except Exception as e:
    print(e)
    print("Invaild Input")
    