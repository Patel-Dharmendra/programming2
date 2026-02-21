# String Built in Function

s = "Python Programming"

print(len(s)) #char ka lenth batata hai
print(s.capitalize())   # First char Capital case show karta hai
print(s.casefold())     # sabhi char Small case Show karega
print(s.lower())        # sabhi char Small case Show karega
print(s.center(30,"*"))    #char ko center me rakhta hai aur aage star ka symol show karta hai
print(s.upper())     # all Char ko Capital Case me karta hai
print(s.find("P"))   # char khon se number par hai ye batata hai
print(s.isalnum())    # true or flase only batata hai but space nhi hona chahiye
print(s.isalpha())    # true or flase only batata hai but space nhi hona chahiye
print(s.replace("P","W"))  #char ko replace karta hai
print(s.title())   #jo char likha hota hai wo print karta hai waise hi
print(s.swapcase())   #case badal deta hai capita ko small case me aur small case ko capital case me

print("-".join(s))