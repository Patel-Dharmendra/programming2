# for i in range(1,11):
#   print(i)
#   if(i==5):
#     break



# i=0

# while(i<=10):
#   i=i+1

#   if(i==8):
#     continue

#   print(i)



# for i in range(1,11):
#   if(i==5):
#     continue
#   print(i)



while True:

    menu = """
  press 1 for prime number
  press 2 for factorial
  press 3 for reverse number
  press 4 for exit
"""

    print(menu)
    choice=int(input("enter your choice :"))

    if(choice==1):
      n=int(input("enter a number :"))
      prime=0

      for i in range(1,n+1,1):
        if(n%i==0):
          prime=prime+1
        
        if(prime==2):
          print("this is a prime number")
        else:
          print("this is a prime number")
    

    if(choice==2):
      n=int(input("enter a number :"))
      fac=1

      for i in range(1,n+1):
        fac=fac*i
      
      print(f"factorial is {fac}")


    if(choice==3):
      n=int(input("enter a number :"))
      sum=0
      rem=0

      while(n!=0):
        rem=n%10
        sum=sum*10+rem
        n=n//10
      
      print(f"reverse value is {sum}")

    if(choice==4):
      print("thank you")
      break