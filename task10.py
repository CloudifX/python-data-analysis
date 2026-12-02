#1 masala 
# def takrorlash(matn,n=2):
#     return (matn + ' ')*n    
# matn = input(" Matnni kiriting>>>")
# n = int(input("nechi marotaba takrorlansin>>>"))
# print(takrorlash(matn, n))

#2 masala 
# def yigindi(*args):
#     a = 0
#     for son in args:
#         a+=son
        
#     return a
# sonlar =[int(son) for son in input('Sonlarni kiriting>>>').split()]
# print(yigindi(*sonlar))

#3 masala 

# def malumot(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# malumot(ism='Ali', yosh=20)

#4 masala 
# def narx(mahsulot,*a,chegirma = 0):
#     jami = 100
#     for i in a:
#         jami+=i
#     jami-=chegirma
#     return jami
# print(narx('pitsa', 20, 30, chegirma=10))

#5 masala 
# def ortacha_sonlar():
#     a = input('Sonlarni kiriting>>>').split()

#     b = [int(son) for son in a]

#     yigindi = 0
#     for son in b:
#         yigindi += son

#     c = len(b)
#     average = yigindi / c

#     return average


# print(ortacha_sonlar())
