#else block is executed only when break in not applied in loop
for i in range(0,5):
    print(i)
else:
    print("No break") 

# Enumerate 
li = [4,25,52]
for i,j in enumerate(li):
    print(i,"->",j) 

