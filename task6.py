#1 masala 
# passport = input('Passport? (ha/yoq): ').lower() == 'ha'
# if passport == True:
#     yosh = int(input('Yosh>>>'))
#     if yosh>=18:
#         print("Saylay olasiz")
#     else:
#         print("saylay olmaysiz Yoshingiz yetmaydi")
# else:
#     print("Saylay olmaysiz")

#2 masala 
# for i in range(1, 6):
#     for j in range(1, 6):
#         print(i, "x", j, "=", i * j)
#     print()

#3 masala
# sonlar = [5, 12, 3, 8, 20, 1]
# for son in sonlar:
#     if son>=10:
#         print(f"{son} katta") 
#     else:
#         print(f"{son} kichik")
#     print()

#4 masala 
# for i in range(1, 6):
#     print('*'* i)
#5 masala 
# matritsa = [[1,2,3],[4,5,6],[7,8,9]]
# yigindi = 0
# for sonlar in matritsa:
#     for son in sonlar:
#         yigindi+=son

# print(yigindi)


                  ################# Task7.py ###############
#1 masala 
# savat = ['non', 'sut', 'olma']
# print(len(savat))

#2 masala 
# mehvalar = []
# mehvalar.append('olma')
# mehvalar.append('banan')
# mehvalar.append('uzum')
# for mehva in mehvalar:
#     print(mehva)

#3 masala 
# son = [10,20,30,40,50]
# print(son[1:4])

#4 masala 
# son= [1,2,3,4,5]
# print(son[4::-1])

#5 masala 
# son=[]
# a = int(input("a sonini kiriting>>>"))
# son.append(a) 
# b = int(input("b sonini kiriting>>>"))
# son.append(b)
# c = int(input("c sonini kiriting>>>"))
# son.append(c)
# d = int(input("d sonini kiriting>>>"))
# son.append(d)
# e = int(input("e sonini kiriting>>>"))
# son.append(e)
# yigindi = 0
# for i in son:
#     yigindi+=i
# ortacha = yigindi/5
# print(ortacha) 

                  ################# Task8.py ###############  
#1 masala 
# t = (10, 20, 30)
# print(t[0])

#2 masala 
# son = [1,2,2,3,3,3,4]
# sonlar = set(son)
# print(sonlar)

#3 masala 
# talaba = {'ism': 'Ali', 'yosh': 20}
# print(talaba['ism'])

#4 masala
# dictionary =  {'Ali': 90, 'Vali': 85, 'Hasan': 78}
# for keys,values in dictionary.items():
#     print(f"{keys} {values}")

#5 masala 
# telefonlar = {'Ali': '99890111', 'Vali': '99890222', 'Hasan': '99890333'}
# ism = input('ismingizni kiriting>>>')
# found= False
# for keys in telefonlar.keys():
#     if ism.lower() == keys.lower():
#         print(telefonlar[keys])
#         found = True
#         break
# if not found:
            
#     print("Bazada yo'q")