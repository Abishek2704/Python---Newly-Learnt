li = [1,2,3,True,[2,3],"hello",584.234,("Hi",2)] 
print(li[0])
print(li[-1])
print(li[2:5])

a = list((1,2,4,"hello",34.2348))
print(a) 

# Creating List with Repeated Elements
a = [0]*4  
print(a)   

#append
li.append(20) 
print(li) 
#extend
li.extend(a) 
print(li) 
#insert
li.insert(1,5)
print(li) 
#update element in index 
li[1] = 4 
print(li) 
#remove 
li.remove(1) 
print(li) 
#pop()
li.pop()
li.pop(2) 
print(li) 
#del 
del li[3]
print(li) 

# Create a List of Tuples in Python
a = [4, 1, 3]
b = ['apple', 'orange', 'cherry']

res = list(zip(a, b))

print(res)

a.sort()

b = a.copy() 
a[1] = 2
print(a) 
print(b) 

#unpacking values 
b = [1,2]
x,y = b 
print(x,y) 