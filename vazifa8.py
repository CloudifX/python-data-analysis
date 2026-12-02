#1 masala 
# a = int ( input (" juft sonini kiriting>>> "))
# b  = a % 2 
# if b == 0:
#     print (f"Raxmat!")
# else :
#     print (f" bu son juft son emas ")


#2 masala 
# name = str(input ( " ismingizni kiriting>>> "))
# print (f" Salom {name.title()} ")
# age  = int ( input ( " yoshingizni kiriting "))
# if age < 4 or age > 60:
#     print( " siz uchun chipta tekin. Tashrif buyurganiz uchun raxmat ")
# elif 4 <= age < 18:
#     print(" siz uchun chipta narxi 1000 sum ")
# else :
#     print(" siz uchun chipta narxi 20000 sum ")

#3 masala 
# products = ['olma' , 'non' , 'go\'sht' , 'qattiq' , ' shokolad' , 'pepsi' , 'yog\'' , 'tuxum' , 'kalbasa' , 'guruch' ]
# purchase = input ( " nima xarid qilmoqchisiz " )
# a = (purchase.lower().split())
# for i in a :
#     if i in products:
#         print (f"{i} bizning do\'konimizda mavjud ")
#     else:
#         print (f" kechirasiz {i} bizning do\'konimizda mavjud emas ")

#4 masala 
# products = ['olma' , 'non' , 'go\'sht' , 'qattiq' , ' shokolad' , 'pepsi' , 'yog\'' , 'tuxum' , 'kalbasa' , 'guruch' ]
# purchase = input ( " nima xarid qilmoqchisiz " )
# a = (purchase.lower().split())
# bor = []
# yoq = []
# for i in a :
#     if i in products:
#         bor.append(i)
#     else:
#         yoq.append(i)
# print (f"{bor} bizning do\'konimizda mavjud mahsulotlar , kechirasiz {yoq} bizning do\'konimizda mavjud bo\'lmagan mahsulot")

#5 masala 
# user_name = [ 'apple', 'grapefruit', 'kareem' ,'gafur', 'simple' ]
# name = input(" yangi user namingizni kiriting ")
# a = name.lower()
# if a in user_name:
#         print(" bu user name band ekan ")
# else:
#         print(f" xush kelibsiz foydalanuvchi {a}") 

#6 masala
# a = int ( input ( " a sonini kiriting>>> "))
# nums =[]
# snums=[]
# for i in range (2 , 10 ):
#     b = a % i
#     if b == 0:
#        nums.append(i) 
#     else :
#        snums.append(i)     
# print ( f" a soni {nums} shu sonlarga qoldiqsiz bolinadi ")