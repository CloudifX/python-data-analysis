#1 masala 
# day = int ( input ( " kunni kiriting>>> " ))
# match day :
#     case 1 :
#         print ( " dushanba " )
#     case 2 :
#         print ( " seshanba " )
#     case 3 :
#         print ( " chorshanba " )
#     case 4 : 
#         print ( " payshanba " )
#     case 5 :
#         print ( " juma " )
#     case 6 :
#         print ( " shanba " )
#     case 7: 
#         print ( " yakshanba ")
#     case _:
#         print ( " bu hafta kunining raqami emas " )


#2 masala 
# evaluate_system = int ( input ( " bahoni kirirting>>> "))
# match evaluate_system :
#     case 1 :
#         print ( " yomon " )
#     case 2 :
#         print ( " qoniqarsiz " ) 
#     case 3 :
#         print ( " qoniqarli " )
#     case 4 :
#         print ( " yaxshi " )
#     case 5 :
#         print ( " a'lo " )
#     case _:
#         print ( " bu baxolash mezonidan yuqori bal kiritilgan " )
        
 
#3 masala  
# month = int ( input ( " nechinchi oyligigni kiriting>>> " ))
# match month :
#     case 1 :
#         print ( " yanvar  " )
#     case 2 :
#         print ( " fevral " )
#     case 3 :
#        print ( " mart " )
#     case 4 : 
#         print ( " aprel " )
#     case 5 :
#         print ( " may " )
#     case 6 :
#         print ( " iyun " )
#     case 7: 
#         print ( " iyul ")
#     case 4 : 
#         print ( " avgust " )
#     case 5 :
#         print ( " sentabr " )
#     case 6 :
#         print ( " oktabr " )
#     case 7: 
#         print ( " noyabr " )
#     case 8:
#         print ( " dekabr " )
#     case _:
#         print ( " bu raqamdagi oy mavjud emas " ) 


#4 masala  
# month = int ( input ( " nechinchi oyligini kiriting>>> " ))
# match month :
#     case 1 :
#         print ( " yanvar 31 kundan iborat  " )
#     case 2 :
#         print ( " fevral 28 yoki 29 kundan ibirat  " )
#     case 3 :
#        print ( " mart 31 kundan iborat" )
#     case 4 : 
#         print ( " aprel 30 kundan iborat " )
#     case 5 :
#         print ( " may  31 kundan iborat " )
#     case 6 :
#         print ( " iyun  30 kundan " )
#     case 7: 
#         print ( " iyul iborat ")
#     case 4 : 
#         print ( " avgust 31 kundan iborat " )
#     case 5 :
#         print ( " sentabr 30 kundan iborat " )
#     case 6 :
#         print ( " oktabr  31 kundan iborat" )
#     case 7: 
#         print ( " noyabr 30 kundan iborat" )
#     case 8:
#         print ( " dekabr 31 kundan iborat " )
#     case _:
#         print ( " bu raqamdagi oy mavjud emas " )  



#5 masala 
# a = int ( input ( " a sonni kiriting>>> " ))
# b = int ( input ( " b sonni kiriting>>> " ))
# c = int ( input ( " ixtiyoriy 1 dan 4 gacha raqam kiriting va sonlar ustida amallar bajariladi " ))
# match c :
#     case 1 :
#         calculation = a + b
#         print ( f" a va b sonning yigindisi {calculation} ga teng " )
#     case 2 :
#         calculation = a - b
#         print ( f" a va b sonning ayirmasi {calculation} ga teng " )    
#     case 3 :
#         calculation = a * b 
#         print ( f" a va b sonning kopaytmasi {calculation} ga teng " )
#     case 4 :
#         calculation = a / b
#         print ( f" a va b sonning bolinmasi {calculation} ga teng " )
#     case _:
#         print ( " 1 dan 4 gacha raqam kirit ahmoq ")
        
        
#6 masala 
# a = int ( input ( " a sonni kiriting>>> " ))
# b = str (input ( " uzunligini birligini kirirting >>> " ).lower)
# match b :
#     case str ( millimetr ) :
#         lenth = a /1000
#         print ( f" {a} millimetr {lenth} metrga teng " ) 
#     case str ( santimetr ):
#         lenth  = a /100
#         print ( f" {a} santimetr {lenth} metrga teng ")
#     case str ( detsimetr ) :
#         lenth = a * 10
#         print ( f" {a} detsimetr {lenth} metrga teng ")
#     case str (metr) :
#         lenth = a
#         print ( f" {a} metr {lenth} metrga teng ")
#     case str ( kilometr ):
#         lenth = a *1000
#         print ( f" {a} kilometr {lenth} metrga teng ") 
#     case _:
#         print ( " men buni hisoblay olmayman " )   
        
        
#7 masala 
# a = int ( input ( " a sonni kiriting>>> " ))
# b = str (input ( " o\'g\'irlikni birligini kiriting >>> " ).lower)
# match b :
#     case str ( milligramm ) :
#         lenth = a /1000000
#         print ( f" {a} milligramm  {lenth} kilogramm teng " ) 
#     case str ( gramm ):
#         lenth  = a /1000
#         print ( f" {a} gramm {lenth} kilogrammga teng ")
#     case str ( kilogramm ) :
#         lenth = a 
#         print ( f" {a} kilogramm {lenth} kilogramm teng ")
#     case str ( sentiner ) :
#         lenth = a*100
#         print ( f" {a} sentiner {lenth} kilogrammga teng ")
#     case str ( tonna ):
#         lenth = a *1000
#         print ( f" {a} tonna {lenth} kilogrammga teng ") 
#     case _:
#         print ( " men buni hisoblay olmayman " )
        

#8 masala    
# D = int ( input ( " kunni kiriting >>> " ))
# M = int ( input ( " oyni kiriting >>> " ))

# oy_nomi = {
#     1: "yanvar", 2: "fevral", 3: "mart", 4: "aprel",
#     5: "may", 6: "iyun", 7: "iyul", 8: "avgust",
#     9: "sentabr", 10: "oktabr", 11: "noyabr", 12: "dekabr"
# }

# match M:
#     case 1 | 3 | 5 | 7 | 8 | 10:
#         if 1 <= D < 31:
#             D += 1
#         elif D == 31:
#             D = 1
#             M += 1
#         else:
#             print ( " Noto\'g\'ri kun " ); exit()

#     case 4 | 6 | 9 | 11:
#         if 1 <= D < 30:
#             D += 1
#         elif D == 30:
#             D = 1
#             M += 1
#         else:
#             print ( " Noto\'g\'ri kun " ); exit()

#     case 2:
#         if 1 <= D < 28:
#             D += 1
#         elif D == 28:
#             D = 1
#             M = 3
#         else:
#             print ( " Noto\'g\'ri kun " ); exit()

#     case 12:
#         if 1 <= D < 31:
#             D += 1
#         elif D == 31:
#             D = 1
#             M = 1
#         else:
#             print ("Noto\'g\'ri kun"); exit()

#     case _:
#         print ( " Bunday oy mavjud emas " ); exit()
# print  ( f"  Ertangi sana: {D} - { oy_nomi[M]  } " ) 

#9 masala  


#10 masala
# Y = str ( input ( " yo\'nalishni kiriting " )).UPPER 
# K = int ( input ( " komandanini sonini kiriting " ))
# match ( Y, K ):
#     case ( _ , 0):
#         location = Y
#     case ( N , 1 ):
#         location = " W "
#     case ("W", 1):
#         location = "S"
#     case ("S", 1):
#         location = "E"
#     case ("E", 1):
#         location = "N"

#     case ("N", 2):
#         location = "E"
#     case ("E", 2):
#         location = "S"
#     case ("S", 2):
#         location = "W"
#     case ("W", 2):
#         location = "N"

#     case _:
#         location = "Noto'g'ri kiritish"

# print( "Robotning yangi yo'nalishi:", location )


#11 masala 
# Y = input("Boshlang'ich yo'nalishni kiriting (N, S, E, W): ").upper()
# K1 = int(input("1-komandani kiriting (0, 1, 2): "))
# K2 = int(input("2-komandani kiriting (0, 1, 2): "))


# match (Y, K1):
#     case (_, 0):
#         Y = Y

#     case ("N", 1):
#         Y = "W"
#     case ("W", 1):
#         Y = "S"
#     case ("S", 1):
#         Y = "E"
#     case ("E", 1):
#         Y = "N"

#     case ("N", 2):
#         Y = "S"
#     case ("E", 2):
#         Y = "W"
#     case ("S", 2):
#         Y = "N"
#     case ("W", 2):
#         Y = "E"

#     case _:
#         print("Noto'g'ri kiritish")
#         exit()


# match (Y, K2):
#     case (_, 0):
#         Y = Y

#     case ("N", 1):
#         Y = "W"
#     case ("W", 1):
#         Y = "S"
#     case ("S", 1):
#         Y = "E"
#     case ("E", 1):
#         Y = "N"

#     case ("N", 2):
#         Y = "S"
#     case ("E", 2):
#         Y = "W"
#     case ("S", 2):
#         Y = "N"
#     case ("W", 2):
#         Y = "E"

#     case _:
#         print("Noto'g'ri kiritish")
#         exit()

# print("Robotning yakuniy yo'nalishi:", Y)


#12 masala       
# import math
# name = input( "Element nomini kiriting (radius, diametr, doiraning_uzunligi, doiraning_yuzi) >>> ").lower()
# value = float(input("Qiymatini kiriting >>> "))
# match name:
#     case "radius":
#         r = value
#         d = 2 * r
#         l = 2 * math.pi * r
#         s = math.pi * r ** 2
#         print(f"Radius={r}, Diametr={d}, Uzunlik={l}, Yuza={s}")
#     case "diametr":
#         d = value
#         r = d / 2
#         l = 2 * math.pi * r
#         s = math.pi * r ** 2
#         print(f"Radius={r}, Diametr={d}, Uzunlik={l}, Yuza={s}")
#     case "doiraning_uzunligi":
#         l = value
#         r = l / (2 * math.pi)
#         d = 2 * r
#         s = math.pi * r ** 2
#         print(f"Radius={r}, Diametr={d}, Uzunlik={l}, Yuza={s}")
#     case "doiraning_yuzi":
#         s = value
#         r = math.sqrt(s / math.pi)
#         d = 2 * r
#         l = 2 * math.pi * r
#         print(f"Radius={r}, Diametr={d}, Uzunlik={l}, Yuza={s}")
#     case _:
#         print("Noto\'g\'ri kiritish ")


#13 masala 
# import math
# name = input( "Element nomini kiriting (katet, gipotenuza, balandlik, yuza ) >>> ").lower()
# value = float(input("Qiymatini kiriting >>> "))
# match name :
#     case "katet":
#         a = value
#         c = a*math.sqrt(2)
#         h = c / 2
#         s = ( c * h ) / 2
#         print ( f" katet {a} gipotenuzasi {c} balandligi {h} va yuzasi esa {s} ga teng ")
#     case "gipotenuza":
#         c = value
#         a = c/math.sqrt(2)
#         h = c / 2
#         s = (c*h)/2
#         print ( f" katet {a} gipotenuzasi {c} balandligi {h} va yuzasi esa {s} ga teng ")
#     case "balandlik":
#         h = value 
#         c = 2*h
#         a = c/math.sqrt(2) 
#         s = (c*h)/2
#         print ( f" katet {a} gipotenuzasi {c} balandligi {h} va yuzasi esa {s} ga teng ")
#     case "yuza" :
#         s = value
#         h = math.sqrt(s)
#         c = 2*h
#         a = c/math.sqrt(2)
#         print ( f" katet {a} gipotenuzasi {c} balandligi {h} va yuzasi esa {s} ga teng ")
#     case _:
#         print("Noto\'g\'ri kiritish ")


#14 masala 
# import math
# name = input( "Element nomini kiriting (tomoni, ichki_radius, tashqi_radius, yuza ) >>> ").lower()
# value = float(input("Qiymatini kiriting >>> "))
# match name :
#     case "tomoni":
#         a = value 
#         r = a*math.sqrt(3)/6
#         R = 2*r
#         s = a**2*math.sqrt(3)/4
#         print ( f" tomoni {a} ichki chizilgan radiusi {r} tashqi chizilgan radius {R} yuza {s} ga teng ")
#     case "ichki_radius" :
#         r = value 
#         a = r/(math.sqrt(3)/6)
#         R = 2*r    
#         s = a**2*math.sqrt(3)/4
#         print ( f" tomoni {a} ichki chizilgan radiusi {r} tashqi chizilgan radius {R} yuza {s} ga teng ")
#     case "tashqi_radius" :
#         R = value 
#         r = R / 2
#         a = r/(math.sqrt(3)/6)
#         s = a**2*math.sqrt(3)/4
#         print ( f" tomoni {a} ichki chizilgan radiusi {r} tashqi chizilgan radius {R} yuza {s} ga teng ")
#     case "yuza":
#         s = value
#         a = math.sqrt(4*s/3)
#         r = a*math.sqrt(3)/6
#         R = 2*r
#         print ( f" tomoni {a} ichki chizilgan radiusi {r} tashqi chizilgan radius {R} yuza {s} ga teng ")
#     case _:
#          print("Noto\'g\'ri kiritish ")  
         
         
#15 masala 
# name = int ( input ( " karta nomini kiriting (1 <= name <= 4) >>> "))
# nums = int ( input ( " sonni kiriting (6 <= nums <= 14) >>> "))

# match ( name, nums ):

#     case (1, 11):
#         print ( " valet g'isht " )
#     case (2, 11):
#         print ( " valet olma " )
#     case (3, 11):
#         print ( " valet chillak " )
#     case (4, 11):
#         print ( " valet qarg'a " )

#     case ( 1, 12 ):
#         print ( " dama g'isht " )
#     case ( 2, 12 ):
#         print ( " dama olma " )
#     case ( 3, 12 ):
#         print ( " dama chillak " )
#     case ( 4, 12 ):
#         print ( " dama qarg'a " ) 

#     case ( 1, 13 ):
#         print( " qirol g'isht " )
#     case ( 2, 13 ):
#         print ( " qirol olma " )
#     case ( 3, 13 ):
#         print ( " qirol chillak " )
#     case ( 4, 13 ):
#         print ( " qirol qarg'a " )

#     case ( 1, 14 ):
#         print ( " tuz g'isht " )
#     case ( 2, 14 ):
#         print ( " tuz olma " )
#     case ( 3, 14 ):
#         print ( " tuz chillak " )
#     case ( 4, 14 ):
#         print ( " tuz qarg'a " )

#     case ( 1, n ) if 6 <= n <= 10:
#         print(f"{n} g'isht")
#     case ( 2, n ) if 6 <= n <= 10:
#         print(f"{n} olma")
#     case ( 3, n ) if 6 <= n <= 10:
#         print(f"{n} chillak")
#     case ( 4, n ) if 6 <= n <= 10:
#         print( f" {n} qarg'a " )

#     case _:
#         print ( " noto'g'ri kiritish " )


#16 masala 
# nums = int ( input ( " yoshingizni kiriting  (20 <= nums <= 69 ) >>>" ))
# match nums :
#     case nums if 20 <= nums <= 69:
#         print ( f" siz {nums} yoshdasiz ")
#     case _:
#         print ( " siz xato son kiritdingiz ")  


# 17 masala
# n = int(input("100–999 oralig'ida son kiriting: "))

# yuz = n // 100
# on = (n // 10) % 10
# bir = n % 10

# natija = ""
# match yuz:
#     case 1: natija = "bir yuz"
#     case 2: natija = "ikki yuz"
#     case 3: natija = "uch yuz"
#     case 4: natija = "to'rt yuz"
#     case 5: natija = "besh yuz"
#     case 6: natija = "olti yuz"
#     case 7: natija = "yetti yuz"
#     case 8: natija = "sakkiz yuz"
#     case 9: natija = "to'qqiz yuz"
# match on:
#     case 1: natija += " o'n"
#     case 2: natija += " yigirma"
#     case 3: natija += " o'ttiz"
#     case 4: natija += " qirq"
#     case 5: natija += " ellik"
#     case 6: natija += " oltmish"
#     case 7: natija += " yetmish"
#     case 8: natija += " sakson"
#     case 9: natija += " to'qson"
# match bir:
#     case 1: natija += " bir"
#     case 2: natija += " ikki"
#     case 3: natija += " uch"
#     case 4: natija += " to'rt"
#     case 5: natija += " besh"
#     case 6: natija += " olti"
#     case 7: natija += " yetti"
#     case 8: natija += " sakkiz"
#     case 9: natija += " to'qqiz"

# print(natija)

         