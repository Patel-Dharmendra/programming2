# file = open("task1.txt" , "w")
# file.write("Hello this is Write Method")
# file.close()

# file = open("task1.txt" , "r")
# print(file.read())
# file.close()

# file = open("task2.txt" , "a")
# file.write("This is Append Method")
# file.close()


# l = []

# for i in range (1,31):
#     l.append(i)

# file = open("list.txt" , "w")
# file.write(str(l))
# file.close()

# file = open("list.txt" , "r")
# print(file.read())
# file.close()


file = open("task8.txt" ,"w+")
file.write("w+ Method")
print(file.tell())
file.seek(0)
print(file.read())
file.close()
