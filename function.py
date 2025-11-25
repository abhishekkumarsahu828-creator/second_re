# def my_fun(country='india' ,state='delhi'):
#     print("Im from ",country + "  and state ",state)
# my_fun("Swden ","row")
# my_fun()
# print("Hello there")
# my_fun(state="gumla")

# def natural_num(n):
#     for x in range(n):
#         print(x)
# natural_num(5)

#========count down ==========

# def countdown(n):
#     if n<=0:
#         print("done")
#     else:
#         print(n)#decending order count down
#         countdown(n-1)
#         print(n)#ascending order count down
# countdown(10)


#=======Factorial of number============

# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
    

 
# print(factorial(7))


#============Fibonacci series us value pe kitna hoga============

# def fibonacci(n):
#     if n<=1:
#         return n
#     else:
       
#         return fibonacci(n-1)+fibonacci(n-2)
  
    
# print(fibonacci(7))

#+++++++++++++++==Fibonacci series generator ++++++++++++++

# def fibonacci():
#     a,b=0,1
#     while True:
#         yield a
#         a,b=b,a+b
        
# gen = fibonacci()
# for _ in range(100):
#     print(next(gen))


#i+++++++++++RAnge use++++++++++++++

# for i in range(1,15,2):
#     print(i)
# print(list(range(1,25,3)))

g=range(1,25,5)
print(len(g))
print(6 in g)
print(5 in g)
