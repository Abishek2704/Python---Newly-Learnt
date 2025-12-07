#Input is taken and split method will split and stored into array 

inputs = [i for i in input().split()]
print(inputs) 
inputs = [int(x) for x in input().split(",")]
print(inputs)

#If you need to collect multiple inputs in a single line and convert them into integers (or another data type), the map() function is useful.
# Take space-separated inputs and convert them to integers
a = map(int, input().split())
print(a) 
# Convert the map object to a list and print it
b = list(a)
print(b) 


nums = "-".join(str(b))  
print(nums) 
