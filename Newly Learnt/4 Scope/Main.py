#Scope define the variable range - local scope and global scope

#this is local scope so scope will be available only in that range so it will not affect other 
a = 10 
def change():
    a = 35
    print(a) 

change()
print(a) 

b = 12 
def change():
    global b
    b = 20 
    print(b) 

print(b) 
change()
print(b) 

#deleting variable 
a = 10 
del a  