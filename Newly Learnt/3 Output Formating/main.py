# format function is used to format the output to our desire
amount = 150.7555
print("Amount: ${:.2f}".format(amount))
# output : 150.76 - only two numbers are printed after decimal 


# end Parameter with '@'
print("Python", end='@')
print("GeeksforGeeks")


# Seprating with Comma
print('G', 'F', 'G', sep=' ') 

# for formatting a date
print('09', '12', '2016', sep='-')

# another example
print('pratik', 'geeksforgeeks', sep='@') 


#printing variable values like in c 
num = 5 
print("The Integer number is %d"%num) 
num = 24.3453
print("The float number is %f"%num) 
print("The Float number is %0.2f"%num)
Str = "Abishek"
print("The Student name is %s"%Str) 

num1,num2 = 1,2
print("Num1 %d Num2 %d"%(num1,num2)) 

#f-string 
num1 = 18
name = "Virat"
print(f"No:{num1} - Name:{name}")


print("I am {} .I am a {}".format("Abishek","Software developer")) 

