# Sign up form
name = input("Enter your name: ")
email = input("Enter your email: ")
password = input("Enter your password: ")
con_password = input("Confirm your password: ")

if name == "" and email == "" and password == "" and con_password == "":
  print("cannot be empty")
else:
  if password == con_password:
    print("Sign up successful")
  else:
    print("Passwords do not match")

# login form

username = input("Enter your username: ")
login_password = input("Enter your password: ")
if username == name and login_password == password:
  print("Login successful")
else:
  print("Invalid username or password")