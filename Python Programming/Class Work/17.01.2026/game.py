import random

lucky = random.randint(1,51)

print ("*******Enter The Number 1 to 51********")

while True:
    num =int(input("Enter Number 1 to 51 :"))

    if (num>51):
        print("Invalied Number")
        break

    elif(num==lucky):
        print("Congrats You Win")
        break

    elif(num>lucky):
        print("Grested Number")

    else:
        print("Smallest Number")
