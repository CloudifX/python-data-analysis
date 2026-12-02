#1 masala 
# a = int ( input ( " a sonini kiriting>>> "))
# if a > 0 :
#     n = a + 1
#     print (n)
# else :
#     print (a)

#2 masala
# a = int ( input ( " a sonini kiriting>>>  "))
# if a > 0 :
#     n = a + 1
#     print (n)
# else :
#     b = a - 2
#     print (b)
    
#3 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# if a > 0 :
#     n = a + 1
#     print (n)
# elif a == 0:
#     print (10)
# else :
#     b = a - 2
#     print (b)
    
#4 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# b = int ( input ( " b sonini kiriting>>>  "))
# c = int ( input ( " c sonini kiriting>>>  "))
# nums  = 0
# if  a > 0:
#     nums +=1
# else :
#     nums +=0
# if  b > 0:
#     nums +=1
# else :
#     nums +=0
# if c > 0:
#     nums +=1
# else :
#     nums +=0
# print (nums)

#5 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# b = int ( input ( " b sonini kiriting>>>  "))
# c = int ( input ( " c sonini kiriting>>>  "))
# pnums = 0
# mnums = 0
# if  a > 0:
#     pnums +=1
# else :
#     mnums +=1
# if  b > 0:
#     pnums +=1
# else :
#     mnums +=1
# if c > 0:
#     pnums +=1
# else :
#     mnums +=1
# print ( f" musbat sonlar {pnums} ta manfiy sonlar esa { mnums} ta ga teng ")

#6 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# b = int ( input ( " b sonini kiriting>>>  "))
# if a > b :
#     print ( f" {a} soni {b} dan katta ")
# else :
#     print ( f"{b} soni {a} sonidan katta " )
    
#7 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# b = int ( input ( " b sonini kiriting>>>  "))
# if a > b :
#     print (" kichigi b soni va tartib raqami 2 ga teng " )
# elif a==b:
#     print (" a va b sonlari teng shunga kichigini tartib raqami 0 ga teng ")
# else :
#     print (" kichigi a sonining tartib raqami 1 ga teng  ")

#8 masala 
# a = int ( input ( " a sonini kiriting>>>  "))
# b = int ( input ( " b sonini kiriting>>>  "))
# if a==b :
#     print ( " ikkalasi teng ")
# elif  a > b :
#     print ( {a} , {b} )
# else :
#     print ( {b}, {a} )
    
#9 masala 
# A = int ( input ( " a sonini kiriting>>> "))
# B = int ( input ( " b sonini kiriting>>> "))
# if A > B:
#     A, B = B, A
#     print (  A , B )
# else :
#   print ( A , B )  
    
#10 masala
# A = int ( input ( " a sonini kiriting>>> "))
# B = int ( input ( " b sonini kiriting>>> ")) 
# if A == B :
#     A = 0
#     B = 0
#     print ( f" A  soni {A} ga B soni esa {B} ga teng ") 
# elif A > B:
#     N = A + B
#     print ( f" A soni {N} ga B soni esa {N} ga teng ")   
# else:
#     N = A + B
    # print ( f" A soni {N} ga B soni esa {N} ga teng ")   
    
#11 masala
# A = int ( input ( " a sonini kiriting>>> "))
# B = int ( input ( " b sonini kiriting>>> ")) 
# if A == B :
#     A = 0
#     B = 0
#     print ( f" A  soni {A} ga B soni esa {B} ga teng ") 
# elif A > B :
#     print ( print ( f" A  soni {A} ga B soni ham {A} ga teng ") )
# else :
#     print ( print ( f" A  soni {B} ga B soni ham {B} ga teng ") )
    
    
#12 masala    
# A = int ( input ( " a sonini kiriting>>> "))
# B = int ( input ( " b sonini kiriting>>> "))     
# C = int ( input ( " c sonini kiriting>>> "))   
# if A > C  and B > C   :
#     print ( f" eng kichigi {C} " )
# elif A > B and C > B :
#     print( f" eng kichigi {B} " )
# else :
#     print ( f" eng kichigi {A} "  )
    
#13 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> "))

# if A >= B and A >= C :
#     eng_katta = A
# elif B >= A and B >= C :
#     eng_katta = B
# else :
#     eng_katta = C

# if A <= B and A <= C:
#     eng_kichik = A
# elif B <= A and B <= C :
#     eng_kichik = B
# else :
#     eng_kichik = C

# result = eng_katta + eng_kichik
# print( f"Eng kichigi {eng_kichik} va eng kattasi {eng_katta} ning yig'indisi {result} ga teng " )

#14 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> "))

# if A >= B and A >= C :
#     eng_katta = A
# elif B >= A and B >= C :
#     eng_katta = B
# else :
#     eng_katta = C

# if A <= B and A <= C:
#     eng_kichik = A
# elif B <= A and B <= C :
#     eng_kichik = B
# else :
#     eng_kichik = C  
# print ( f" Berilgan sonlarning eng kichigi {eng_kichik} eng kattasi {eng_katta} ga teng") 

#15 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> ")) 
# if A >= B and A >= C :
#     eng_katta = A
# elif B >= A and B >= C :
#     eng_katta = B
# else :
#     eng_katta = C
# if A > B and B > C or ( B > A and B < C ):
#     average = B
# elif B > A and A > C or ( C > A and A > B ):
#     average = A
# else :
#     average  = C
# calculation = average +  eng_katta  
# print ( calculation )

#16 masala
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> ")) 
# if A < B < C :
#     A = A*2
#     B = B*2 
#     C = C*2 
#     print ( A , B , C )
# else :
#     A = A*(-1 )
#     B = B*(-1 )
#     C = C*(-1 )   
#     print ( A , B , C )
    
    
#17 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> ")) 
# if A < B < C or A > B > C:
#     A = A*2
#     B = B*2 
#     C = C*2 
#     print ( A , B , C )
# else :
#     A = A*(-1 )
#     B = B*(-1 )
#     C = C*(-1 )   
#     print ( A , B , C )  
    
    
#18 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> "))
# if A == B and A != C :
#     print (3)
# elif B == C and B != A :
#     print ( 1 )
# elif A == C  and B != A:
#     print (2)
# else :
#     print ( " sen ikkita bir xil son kiritmading ")  
    
    
#19 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> "))
# D = int(input("D sonini kiriting >>> "))
# if A == B == C and A != D :
#     print (4)
# elif B == C ==D and B != A :
#     print ( 1 )
# elif A == C == D  and B != A:
#     print (2)
# elif A == B == D and A != C:
#     print (3)
# else :
#     print ( " sen ikkita bir xil son kiritmading ")  


#20 masala 
# A = int(input("a sonini kiriting >>> "))
# B = int(input("b sonini kiriting >>> "))
# C = int(input("c sonini kiriting >>> "))
# if abs(A - B) >= abs(A - C):
#     lenth = abs(A - C)
#     print(f"A nuqtaga eng yaqin nuqta orasidagi masofa {lenth} ga teng")
# elif abs(A - B) <= abs(A - C):
#     lenth = abs(A - B)
#     print(f"A nuqtaga eng yaqin nuqta orasidagi masofa {lenth} ga teng")
# else:
#     print("biz buni aniqlay olmaymiz")


#21 masala
# X = int(input("x sonini kiriting >>> "))
# Y = int(input("y sonini kiriting >>> ")) 
# if  X== 0 and Y == 0 :
#     print ( 0 )
# elif Y == 0 and  X != 0 :
#     print ( 1 )
# elif X == 0 and Y != 0 :
#     print ( 2 )                                                                   
# else :
#     print ( 3 )


#22 masala 
# X = int(input("x sonini kiriting >>> "))
# Y = int(input("y sonini kiriting >>> ")) 
# if X > 0 and Y > 0 :
#     print ( 1 )
# elif X < 0 and Y < 0 :
#     print ( 3 ) 
# elif X > 0 and Y < 0 :
#     print ( 4 )
# elif X < 0 and Y > 0 :
#     print ( 2 )
# else :
#     print ( " berilgan buqta ox yoki oy nuqtasida joylashgan " )
    
#23 masala
# x1 = int(input("x1 ni kiriting>>> "))
# y1 = int(input("y1 ni kiriting>>> "))

# x2 = int(input("x2 ni kiriting>>> "))
# y2 = int(input("y2 ni kiriting>>> "))

# x3 = int(input("x3 ni kiriting>>> "))
# y3 = int(input("y3 ni kiriting>>> "))
# if (x1 == x2 or x1 == x3 or x2 == x3) and (y1 == y2 or y1 == y3 or y2 == y3):
#     if x1 == x2 :
#         x4 = x3
#     elif x1 == x3 :
#         x4 = x2
#     else :
#         x4 = x1
#     if y1 == y2 :
#         y4 = y3
#     elif y1 == y3 :
#         y4 = y2
#     else :
#         y4 = y1
#     print ( f" x4 {x4}  ga va y4 {y4} ga teng ")
# else:
#     print( " Xatolik: berilgan nuqtalar o\'qlarga parallel to\'g\'ri to\'rtburchak hosil qilmaydi " )
 
#24 masala
# import math 
# x = int(input("x1 ni kiriting>>> "))
# if x > 0 :
#     f = 2*math.sin(x)
#     print ( f )
# else :
#     f = x - 6
#     print ( f ) 

#25 masala 
# import math 
# x = int(input("x ni kiriting>>> "))
# if x < -2 or x > 2 :
#     f = 2*x 
#     print ( f )
# else :
#     f = -3*x
#     print ( f )

#26 masala 
# import math 
# x = int(input("x ni kiriting>>> "))
# if x <= 0 :
#     f = -x
#     print ( f )
# elif 0 < x < 2 :
#     f = x**2
# else :
#     print ( 4 )

#27 masala 
# import math 
# x = float(input("x ni kiriting>>> "))
# if x < 0 :
#     print ( 0 )
# else : 
#     if math.floor(x)%2 == 0:
#         print ( 1 )
#     else :
#         print ( -1 )
        

#28 masala 
# x = int ( input ( " hohlagan yilingizni kiriting "))
# n =  x % 4
# v = x % 400 
# t = x % 100
# if x > 0  and (n == 0 and t != 0 or v == 0 ) :
#     print (" kabisa yili ")
# else :
#     print ("  bu kabisa yili emas")   
     
#29 masala 
# x = int ( input ( " Sonni kiriting  "))
# n = x % 2
# v = abs( x ) % 2
# if x > 0  and n == 0:
#     print ( " musbat juft son ")
# elif x > 0 and n != 0 :
#     print ( " musbat toq son  " )
# elif x < 0 and v == 0 :
#      print ( " manfiy juft son " )
# elif x < 0 and v != 0 :
#     print ( " manfiy toq son  " )
# else : 
#     print ( " bu son 0 ga teng ")
    
#30 masala 
# x = int ( input ( " Sonni kiriting  "))
# m = abs(x) / 100
# v = abs(x) / 10
# n = x % 2

# if 0 < x < 1000  and n == 0 and m >= 1:
#     print ( " 3 xonali musbat juft son ")
# elif 0 < x < 1000 and n != 0 and  m >= 1 :
#     print ( " 3 xonali musbat toq son  " )
# elif 0 < x < 1000 and n == 0 and v >= 1 :
#      print ( " 2 xonali juft son " )
# elif x < 0 and v != 0 and  v >= 1 :
#     print ( " 2 xonali toq son  " )
# else : 
#     print ( " bu son 10 dan kichkina ")