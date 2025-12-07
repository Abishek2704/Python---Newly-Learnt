#args gets mutiple value and store it as tuple 
def func(*args):
    print(args) 
    for para in args:
        print(para)

func("hi","hello","bye") 

#kwargs stores them as key value pair in dictionary 
def func(**kwargs):
    print(kwargs)
    for key,value in kwargs.items():
        print(key,"->",value) 

func(a=1,b=2) 