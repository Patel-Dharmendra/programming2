right angel pattern

def pattern1():
  for i in range(1,6):
    for j in range(1,i+1):
      print("*",end="")
    print()

pattern1()



right angel pattern

def pattern2():
  for i in range(1,6):
    for k in range(1,6-i):
      print(" ",end="")
    for j in range(1,i+1):
      print("*",end="")
    print()

pattern2()



triangle pattern

def pattern3():
  for i in range(1,6):
    for k in range(1,6-i):
      print(" ",end="")
    for j in range(1,i+1):
      print(" *",end="")
    print()

pattern3()



pyramid pattern

def pattern4():
  for i in range(1,6):
    for k in range(1,6-i):
      print(" ",end="")
    for j in range(1,i+1):
      print(" *",end="")
    print()
  for i in range(5,0,-1):
    for k in range(1,6-i):
      print(" ",end="")
    for j in range(1,i+1):
      print(" *",end="")
    print()

pattern4()



right angel pattern

for i in range(1,6):
  print("*"*i)



left angel pattern

for i in range(1,6):
  print(" "(6-i),""*i)



triangle pattern

for i in range(1,6):
  print(" "*(6-i)," *"*i)


pyramid pattern

for i in range(1,6):
  print(" "*(6-i)," *"*i)
for i in range(5,0,-1):
  print(" "*(5-i)," *"*i)