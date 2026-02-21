try:

    import random

    d = {}
    otp = random.randint(1001,9999)

    while True:
        menu = """
        Press 1 for Signup
        Press 2 for Login
        Press 3 for Forgot-Password
        Press 4 for Exit    
    """
        print(menu)
        choice = int(input("Enter your Choice : "))

        if choice==1:
            name = input("Enter your Name : ")
            email = input("Enter your Email-Id : ")
            mobile = int(input("Enter Your Mobile number : "))
            password = int(input("Enter your Password : "))
            cpassword = int(input("Enter your confirm password : "))

            if password==cpassword:
                d['email']=email
                d['password']=password
                d['mobile']=mobile
                print("Signup Successfully !!")

            else:
                print("Password & Confirm Password does not match")

        elif choice==2:
            email = input("Enter your Email-Id : ")
            password = int(input("Enter your Password : "))

            if email==d['email']:
                if password==d['password']:
                    print("Login Successfully !!")
                else:
                    print("Password does not Match !!")

            else:
                print("Email does not Match !!")

        elif choice==3:
            mobile = int(input("Enter Your Mobile number : "))

            if d['mobile']==mobile:
                print("Your OTP is : ",otp)

                uotp = int(input("Enter Uotp : "))
                if otp==uotp:
                    password = int(input("Enter Password : "))

                    d['password']=password
                    print("Password Updated Successfully !!")
                else:
                    print("Invalid OTP !!")

            else:
                print("Mobile Number does not Match!!")

        elif choice==4:
            print("Thank You !!")
            break

        else:
            print("Invalid Choice !!")
            break1

except Exception as e:
    print(e)
    print("Invalid")


