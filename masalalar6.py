#1 masala 
# k = int ( input ( " k sonini kiriting " ))
# n = int ( input ( " n sonini kiriting " ))
# for i in range(n) :
#     print (k)
    
    
#2 masala 
# a = int ( input ( " a sonini kiriting " ))
# b = int ( input ( " b sonini kiriting " ))
# if a < b :
#     c= b+1
#     for k in range (a , c):
#         print (k)
# else :
#     print ( " a sonidan b soni kiochik ")
    
    
#3 masala 
# a = int ( input ( " a sonini kiriting " ))
# b = int ( input ( " b sonini kiriting " ))
# if a < b :
#     c= a + 1
#     for k in reversed ( range (c , b)) :
#         print (k)
# else :
#     print ( " a sonidan b soni kiochik ")
    
    
# 4 masala 
# cost = int ( input ( " konfetning narxini kiriting>>> "))
# if cost > 0 :
#     for k in range (1,11):
#         nums = k*cost
#         print (f"{k} kg konfetning narxi {nums}")
# else :
#     print ( " narxni togri kiriting ")
    
    
#5 masala
# cost = int ( input ( " konfetning narxini kiriting>>> "))
# if cost > 0 :
#     for k in range (1, 11) :
#         nums = (k/10)*cost
#         print (f"{k/10} kg konfetning narxi {nums}")
# else :
#     print ( " narxni togri kiriting ")
    
    
#6 masala 
# cost = int ( input ( " konfetning narxini kiriting>>> "))
# if cost > 0 :
#     for k in range ( 12, 21) :
#         nums = (k/10)*cost
#         print (f"{k/10} kg konfetning narxi {nums}")
# else :
#     print ( " narxni togri kiriting ")
    
    
#7 masala 
# a = int ( input ( " a sonini kiriting " ))
# b = int ( input ( " b sonini kiriting " ))
# if a < b :
#     c = list(range( a, b+1 ))
#     print(sum(c)) 
# else :
#     print ( " a soni b sonidan katta ")
    
    
#8 masala 
# a = int ( input ( " a sonini kiriting " ))
# b = int ( input ( " b sonini kiriting " ))
# if a < b :
#     calculation = 1
#     for k in range( a, b+1 ):
#         calculation = calculation * k
#     print(f"a dan b gacha bo\'lgan sonlar ko\'paytmasi: {calculation}") 
# else :
#     print ( " a soni b sonidan katta ")
    
    
#9 masala 
# a = int ( input ( " a sonini kiriting " ))
# b = int ( input ( " b sonini kiriting " ))
# if a < b :
#     for k in range ( a, b+1 ):
#         nums = k **2
#         print (  f" {k} soninig kvadrati {nums} ga teng ")
        
        
#10 masala
# a = int ( input ( " a sonini kiriting " ))
# if a > 0 :
#     s = 0
#     for k in range (1, a+1 ):
#         s = s + 1/k
        
#     print (s)
    
# else :
#     print (' sonni xato kiritdingiz ')
    
#11 masala 
# a = int ( input ( " a sonini kiriting " ))
# if a > 0 :
#     s = 0
#     for k in range (1, 2*a + 1 ):
#         s = s + (k+1)**2     
#     print (s)
# else :
#     print (' sonni xato kiritdingiz ')    


#12 masala  
# a = int ( input ( " a sonini kiriting>>> "))
# if a > 11 :
#     calculation = 1
#     for k in range ( 11, a + 1 ) :
#         calculation = calculation *(k/10)
#     print ( calculation )
# else :
#     print (' sonni xato kiritdingiz ')   
    
    
#13 masala 
# a = int ( input ( " a sonini kiriting>>> "))
# fsult = 0
# ssult = 0
# if a > 0:
#     for k in range ( 11, a , 2):
#         fsult = fsult + k
#     for f in range ( 12, a, 2):
#         ssult = ssult + f
#     calculation = (fsult - ssult)/10
#     print (calculation)
# else:
#     print ( " xato son kiritdingiz ")


#14 masala
# n = int ( input ( " n sonini kiriting>>> "))
# s = 0
# for i in range(1, n + 1):
#     s = s + (2 * i - 1)
#     print(f"{i} ning kvadrati = {s}")


#15 masala 
# import math
# n = int ( input ( " n sonini kiriting>>> "))
# a = float ( input ( " a sonini kiriting>>> "))
# result=1
# for i in range(n):
#     result=result*a
#     print(f"i is {i}")
#     print(f"result is {result}")
    
# if n<1:
#     result=1/result
    
# print(f"result is {result}")

#16 masala 
# import math
# n = int ( input ( " n sonini kiriting>>> "))
# a = float ( input ( " a sonini kiriting>>> "))
# for i in range(1, n+1 ):
#     result = a **i
#     print(f" {a} power of {i} is equal to {result}")
    
# if n<1:
#     result=1/result
    
# print(f"result is {result}")

#17 masala 
# n = int ( input ( " n sonini kiriting>>> "))
# a = float ( input ( " a sonini kiriting>>> "))
# result = 0
# for i in range (0, n+1 ):
#     result = result+a**i
#     print ( result )
    
#18 masala     
# a = float(input("a sonini kiriting>>> "))
# n = int(input("n sonini kiriting>>> "))

# result = 0

# for i in range(0, n + 1):
#     result = result + ((-1) ** i) * (a ** i)

# print(result)


# 19 masala 
# n = int(input("n sonini kiriting>>> "))
# result = 1
# for i in range (1, n+1 ):
#     result = result*i
# print( result) 

#20 masala 
# n = int(input("n sonini kiriting>>> "))
# overall = 0
# result = 1
# for i in range (1, n+1 ):
#     result = result*i
#     overall = overall + result 
# print(overall) 

#21 masala 
# n = int(input("n sonini kiriting>>> "))
# overall = 1
# result = 1
# for i in range (1, n+1 ):
#     result = result*i
#     overall = overall + 1/result 
# print(overall)

#22 masala 
# a = float(input("a sonini kiriting>>> "))
# n = int(input("n sonini kiriting>>> "))
# overall = 1
# result = 1
# for i in range (1, n+1 ):
#     result = result*i
#     overall = overall + (a**i)/result
# print (overall) 

# 23 masala 
# a = float(input("a sonini kiriting>>> "))
# n = int(input("n sonini kiriting>>> "))
# overall = 1
# result = 1
# for i in range (1, n+1 ):
#     result = result*i
# 