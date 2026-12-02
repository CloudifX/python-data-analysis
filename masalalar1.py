#1 masala
#a = int(input("Kvadratning tomonini kiriting>>"))
#P = 4*a
#print(P)

#2 masala
#a = int(input( " Kvadratning tomonini kiriting>>> "))
#s = a**2
#print(s)

#3 masala
#fnumber = int(input(" a sonini kiriting>>> "))
#snumber = int(input(" b sonini kiriting>>> "))
#p=2*( fnumber + snumber)
#s= fnumber*snumber
#print(f"perimetri {p} ga teng, yuzasi {s} ga teng")

#4 masala
#d = int(input(" aylananing  diametrini kiriting>>> "))
#pi = 3.14
#L= pi*d
#print(f" aylananing uzunligi {L} ga teng" )

#5 masala
#a = int(input("kubning a tomonini kiriting>>> "))
#v = a**3
#s = 6*a**2
#print( f" kubning hajmi {v},  va to\'la sirti {s} ga teng")

#6 masala
#a = int(input( " paralelepipedning a tomonini kiriting>>> "))
#b = int(input( " paralalepipedning b tomonini kiriting>>> "))
#c = int(input( " paralelepipedning c tomonini kiriting>>> "))
#v = a*b*c
#s = 2*(a*b + b*c + a*c)
#print(f"paralelepipedning hajmi {v} va to\' la sirti {s} ga teng")

#7 masala
#r = int(input("doiraning radiusini kiriting>>>" ))
#pi = 3.14
#L = 2*pi*r
#S = pi* r**2
#print(f"Doiraning uzunligi {L} ga va yuzasi esa {S} ga teng")

#8 masala
# a = int( input (" a sonini kiriting>>>"))
# b = int( input (" b sonini kiriting>>>"))
# c = (a + b)/2
# print(f" a va b sonini o\'rtacha qiymati {c} ga teng")

# 9 masala
# import math
# a = int(input("sonni kiriting"))
# b = int(input("sonni kiriting"))
# if a>0 and b>0:
#     s=math.sqrt((a*b)/2)
#     print(s)

#10 masala
# a = int(input(" a sonini kiriting>>> "))
# b = int(input(" b sonini kiriting>>> "))
# if a!=0 and b!=0:
#     ab = a+b
#     ac = a-b
#     df = a**2
#     cf = b**2
#     print(f" yig\'indisi {ab} ga ayirmasi {ac} ga teng a sonining kvadrati {df} g va b sonini kvadrati {cf} ga teng")
# else:
#     print(" wrong")

#11 masala
# a = int(input(" a sonini kiriting>>> "))
# b = int(input(" b sonini kiriting>>> "))
# if a!=0 and b!=0:
#      ab = a+b
#      ac = a*b
#      cf = abs(a)
#      df = abs(b)
#      print(f" a va b sonining yig\'indisi va ko\'paytmasi {ab} va {ac} ga teng  a va b sonining moduli esa {cf} va {df} ga teng ")

#12 masala

#a = int(input(" to\'g\'ri uchburchakning a tomonini kiriting>>>"))
#b = int(input(" to\'g\'ri uchburchakning b tomonini kiriting>>>"))
#c = (a**2 + b**2)**(1/2)
#p = a + b + c
#print(f" to\'g\' ri birchakli uchburchakning gipotunuzasi {c} ga va peripmetri {p} ga teng")

#13 masala
# FR = int(input(" birinchi aylananing radiusini kiriting >>> "))
# SR = int(input(" ikkinchi aylananing radiusuni kiriting >>>  "))
# if FR>SR:
#     pi = 3.14
#     fs = pi*FR 
#     ss = pi*SR 
#     ths = fs-ss 
#     print(f" ths ning qiymati {ths} ga teng")
# else:
#     print( " wrong")

#14 masala 
# R = int( input(" doiraning radiusini kiriting>>>"))
# pi = 3.14
# L = 2*pi*R
# S = pi*R**2
# print(f"doiraning uzunligi {L} ga va yuzasi {S} ga teng")

#15 masala
# import math
# S = int(input("doiraning yuzasini kiriting>>>"))
# pi = 3.14
# r = math.sqrt(S/pi)
# d = 2*r
# print(f" doiraning radiusi {r} ga va diametri esa {d} ga teng")

#16 masala
# fx = int(input( "x1 sonini kiriting"))
# sx = int(input( "x2 sonini kiriting"))
# L = abs(fx-sx)
# print(f"ikkita nuqta orasidagi masofani qiymati{L}")

#17 masala 
# A = int(input(" x o\'qidagi A sonini kiriting"))
# B = int(input(" x o\'qidagi B sonini kiriting"))
# C = int(input(" x o\'qidagi C sonini kiriting"))
# AB = abs(A - B)
# AC = abs(A - C)
# BC = abs(B - C)
# print(f" AB ning qiymati {AB}, AC ning qiymati {AC}, BC ning qiymati esa {BC} ga teng")

#18 masala
# import random
# A,B,C = sorted((random.sample(range(-10,10),3)))
# print("A:",A)
# print("B:",B)
# print("C:",C)
# AC=abs(A-C)
# BC= abs(B-C) 
# DF= AC*BC
# print( f" ac {AC} ga va bc{BC} ga teng kopaytmasi {DF}")
    
# A = int(input("x o\'qidagi A sonini kiriting: "))
# B = int(input("x o\'qidagi B sonini kiriting: "))
# C = int(input("x o\'qidagi C sonini kiriting: "))

# if (A < C < B) or (B < C < A):
#     AC = abs(A - C)
#     CB = abs(C - B)
#     DF = AC * CB
#     print(f"AC kesmaning CB kesmaga ko\'paytmasi {DF} ga teng")
# else:
#     print("C nuqta A va B orasida joylashmagan")

# 19 masala
# fx = int(input(" x1 ning qiymatini kiriting>>> "))
# fy = int(input(" y1 ning qiymatini kiriting>>> "))
# sx = int(input(" x2 ning qiymatini kiriting>>> "))
# sy = int(input(" y2 ning qiymatini kiriting>>> "))
# fxy = abs(fx - sy)
# sxy = abs(sx - fy)
# p = 2*(fxy+sxy)
# s = fxy*sxy
# print(f" perimetri {p} ga yuzasi esa {s} ga teng")

#20 masala
# import math
# fx = int(input(" x1 ning qiymatini kiriting>>> "))
# fy = int(input(" y1 ning qiymatini kiriting>>> "))
# sx = int(input(" x2 ning qiymatini kiriting>>> "))
# sy = int(input(" y2 ning qiymatini kiriting>>> "))
# l = math.sqrt( (fx-sx)**2 + (fy-sy)**2)
# print(f"berilgan kordinatalar orasidagi masofa {l} ga teng")

#21 masala
# import math
# fx = int(input(" x1 ning qiymatini kiriting>>> "))
# fy = int(input(" y1 ning qiymatini kiriting>>> "))
# sx = int(input(" x2 ning qiymatini kiriting>>> "))
# sy = int(input(" y2 ning qiymatini kiriting>>> "))
# tx = int(input(" x3 ning qiymatini kiriting>>> "))
# ty = int(input(" y3 ning qiymatini kiriting>>> "))
# a = math.sqrt( (fx-sx)**2 + (fy-sy)**2)
# b = math.sqrt( (sx-tx)**2 + (sy-ty)**2)
# c = math.sqrt( (fx-tx)**2 + (fy-ty)**2)
# p = (a + b + c)/2
# s = math.sqrt(p*(p-a)*(p-b)*(p-c))
# print(f"uchburchakning perimetri {p} ga yuzi esa {s} ga teng")

#22 masala
# A = int ( input ( " a sonini kiriting>>> " ))
# B = int ( input ( " b sonini kiriting>>> " ))
# A, B = B, A
# print(f" {A} va {B} ")

#23 masala
# A = int ( input ( " a sonini kiriting>>> " ))
# B = int ( input ( " b sonini kiriting>>> " ))
# C = int ( input ( " c sonini kiriting>>> " ))

# A, B ,C = C, A, B
# print(f" {A} va {B} va {C} ")

#24 masala
# A = int ( input ( " a sonini kiriting>>> " ))
# B = int ( input ( " b sonini kiriting>>> " ))
# C = int ( input ( " c sonini kiriting>>> " ))

# A, B ,C = B, C, A
# print(f" {A} va {B} va {C} ")

#25 masala
# x = int ( input ( " x ning qiymatini kiriting>>> ")) 
# y = 3*x**6 -6*x**2 - 7
# print(f" y funksiyaning qiymati x {x} ga teng bo\'lganda {y} ga teng bo\'ladi ")

#26 masala 
# x = int ( input ( " x ning qiymatini kiriting>>> ")) 
# y = 4*( x - 3)**6 - 7*(x - 3)**3 + 2
# print(f" y funksiyaning qiymati x {x} ga teng bo\'lganda {y} ga teng bo\'ladi ")

#27 masala
# A = int ( input ( " A ning qiymatini kiriting>>> ")) 
# a = A**2
# b = A**4
# c = A**8
# print(f" A sonining 2 darajasi {a} , 4 darajasi {b} va 8 darajasi {c} ga teng ")

#28 masala
# A = int ( input ( " A ning qiymatini kiriting>>> ")) 
# a = A**2
# b = A**3
# c = A**5
# d = A**10
# f = A**15
# print(f" A sonining 2 darajasi {a} , 3 darajasi {b}  5 darajasi {c} 10 darajasi {d} va 15 darajasi {f} ga teng ")

#29 masala
# a = float (input ( " a sonini kiriting>>> " ))
# pi = 3.14
# if 0 < a < 360 :
#     b = a*pi/180
#     print ( f" a gradusi {b} radianga teng ")
# else :
#     print ( " xatolik chunki a 0 va 360 gradus oralig\'ida emas")

#30 masala 
# import math
# a = float (input ( " a sonini kiriting>>> " ))
# if 0 < a < 2 * math.pi :
#     b = a*180/math.pi
#     print ( f" a radian {b} gradusiga teng ")
# else :
#     print ( " xatolik chunki a 0 va 360 gradus oralig\'ida emas")

#31 masala
# T = int  ( input ( " tempraturani farangeytda kiriting>>> "))
# t= (T-32)*5/9   
# print ( f" temperatura {t} gradusda") 

#32 masala
# t= int  ( input ( " tempraturani selsiyda kiriting>>> "))
# T = 9*t/5 + 32
# print ( f" temperatura {T} farangaeytda") 

#33 masala
# x = int ( input ( " jami konfetning miqdorini kiriting kgda>>> "))
# A = int ( input ( " jami konfetning narxini kiriting sumda>>> " ))
# y = int ( input ( "sotib olmoqchi bo\'lgan konfet miqdorini kiriting>>> "))
# calculation = 1*A/x  + y* A/x
# print ( f" 1 kg va y kg konfetning jami narxi {calculation} sumga teng")

#34 masala 
# x = int ( input ( " Qizil konfetning miqdorini kiriting kgda>>> "))
# A = int ( input ( " Qizil konfetning narxini kiriting sumda>>> " ))
# y = int ( input ( " Yashil konfetning miqdorini kiriting kgda>>> "))
# B = int ( input ( " Yashil konfetning narxini kiriting sumda>>> " ))
# if x/A > y/B :
#     fcost = x/A
#     scost = y/B
#     expensive = x/A - y/B
#     print ( f" qizil konfet narxi yashil konfet narxidan {expensive} ga qimmat")
# else:
#     fcost = x/A
#     scost = y/B
#     expensive = abs(x/A - y/B)
#     print ( f" qizil konfet narxi yashil konfet narxidan {expensive} arzon")    

#35 masala 
# v = int ( input (" qayiqning tezligini kiriting>>> "))
# vd = int ( input ("daryo oqimining tezligini kiriting>>> "))
# tq = int ( input ("daryo oqimiga qarshi harakatlanish vaqti>>> "))
# tb = int ( input ("daryo oqimi bo\'ylab harakatlanish vaqti>>> "))
# if v>vd :
#     S = (v-vd)*tq + (v+vd)*tb
#     print(f" bosib o\'tilgan yo\'lni uzunligi {S} ga teng")
# else:
#     print(f"qayiq harakatlanmagan aksincha uni oqizib ketgan ahmoq")

#36 masala 
# v1 = int ( input ( " birinchi avtomobilning tezligini kiriting>>> "))
# v2 = int ( input ( " ikkinchi avtomobilning tezligini kiriting>>> "))
# s = int ( input ( " ular orasidagi masofani kiriting>>> "))
# t = int ( input ( " ular harakatlangan vaqt miqdorini kiriting>>> "))
# s = v1*t +v2*t +s
# print(f" ular orasidagi maofa {t} vaqtan keyin {s} ga yetgan ")

#37 masala 
# v1 = int ( input ( " birinchi avtomobilning tezligini kiriting>>> "))
# v2 = int ( input ( " ikkinchi avtomobilning tezligini kiriting>>> "))
# s = int ( input ( " ular orasidagi masofani kiriting>>> "))
# t = int ( input ( " ular harakatlangan vaqt miqdorini kiriting>>> "))
# s =s -(v1+v2) *t 
# print(f" ular orasidagi maofa {t} vaqtan keyin {s} ga yetgan ")

#38 masala
# A = int ( input ("A ni qiymatini kiriting>>> "))
# B = int ( input ("B ni qiymatini kiriting>>> "))
# if A==0 :
#     print( "error")
# else:
#     x= -B/A
#     print( f" tenglamaning yechimi x= {x}")

#39 masala 
# import math
# A = int ( input ("A ni qiymatini kiriting>>> "))
# B = int ( input ("B ni qiymatini kiriting>>> "))
# C = int ( input ("C ni qiymatini kiriting>>> "))
# D = B**2 - 4*A*C
# if D > 0 and A!=0 :
#     x1 = ( -B + math.sqrt(D))/(2*A)
#     x2 = ( -B - math.sqrt(D))/(2*A)
#     print(f" tenglamaning yechimlari x1 va x2 {x1} {x2} ga teng")
# else :
#     print( " error ")

#40 masla 
# A1 = int ( input ("A1 ni qiymatini kiriting>>> "))
# B1 = int ( input ("B1 ni qiymatini kiriting>>> "))
# C1 = int ( input ("C1 ni qiymatini kiriting>>> "))
# A2 = int ( input ("A2 ni qiymatini kiriting>>> "))
# B2 = int ( input ("B2 ni qiymatini kiriting>>> "))
# C2 = int ( input ("C2 ni qiymatini kiriting>>> "))
# D = A1*B2 - A2*B1 
# Y = A1*C1 - A2*C1 
# X = (C1*B2 - C2*B1)/D
# if A1*X +B1*Y == C1 and A2*X + B2*Y == C2 :
#     print ("tenglamaning yechimlari {X}, {y}")
# else :
#     print ( " yechimga ega emas " )
