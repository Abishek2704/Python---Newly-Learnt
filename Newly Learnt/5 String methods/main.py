name = "hello world"
print(name.capitalize())
print(name.find("e"))
print(name.upper())
print(name.lower())
print(name.isalnum())
print(name.isalpha())
print(name.isdecimal())
print(name.isdigit())
print(name.isnumeric())
print(name.isspace()) 
print(name.isupper())
print(name.islower())
print(list(name)) 
a = list(name)
print("-".join(a)) 
print(name.title())
print(name.swapcase())
print(name.replace("l","t"))
print("  hello ".strip()) 

#String access 
s = "abcdefghijklmno"
print(s[0],s[4])
print(s[-1],s[-3])
print(s[1:5])
print(s[0:8:2])
print(s[2:])
print(s[:4])
print(s[-5:-2]) 
print(s[-8:-1:2])
print(s[1::])
print(s[::2]) #skip one and print 
print(s[::-1])

s1 = s[::] # string copy 
s = s + "abcd"
print(s)
print(s1) 
s = "faskdj"
print(s,s1) 