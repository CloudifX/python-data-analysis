#1 masala 
# names = {'integer':'butun sonlar','integer': 'butun sonlar',
#     'float': 'o\'nlik haqiqiy sonlar',
#     'string': 'matn turi',
#     'boolean': 'mantiqiy qiymat True yoki False',
#     'list': 'ro\'yxat o\'zgaruvchilar to\'plami',
#     'tuple': 'o\'zgarmas ro\'yxat',
#     'set': 'takrorlanmaydigan elementlar to\'plami',
#     'dictionary': 'kalit-qiymat lug\'ati',
#     'if': 'shart operatori',
#     'elif': 'aks holda agar',
#     'else': 'aks holda',
#     'for': 'takrorlash sikli',
#     'while': 'shartli sikl',}
# for key, value in set(names.items()):
#     print(f"lug\'at :{key}")
#     print(f"ma\'nosi : {value}")


#2 masala 
# countries = {'Uzbekiston': 'Toshkent',
#     'Qozogiston': 'Astana',
#     'Qirgiziston': 'Bishkek',
#     'Tojikiston': 'Dushanbe',
#     'Turkmaniston': 'Ashxobod',
#     'Rossiya': 'Moskva',
#     'AQSH': 'Vashington',
#     'Turkiya': 'Anqara',
#     'Fransiya': 'Parij',
#     'Yaponiya': 'Tokio'}
# for davlatlar in set(countries.keys()):
#     print ( f" davlatlar : {davlatlar}")
    
    
# for poytaxtlar in set(countries.values()):
#     print ( f" poytaxtlar : {poytaxtlar}") 

#3 masala 
# countries = {'Uzbekiston': 'Toshkent',
#     'Qozogiston': 'Astana',
#     'Qirgiziston': 'Bishkek',
#     'Tojikiston': 'Dushanbe',
#     'Turkmaniston': 'Ashxobod',
#     'Rossiya': 'Moskva',
#     'AQSH': 'Vashington',
#     'Turkiya': 'Anqara',
#     'Fransiya': 'Parij',
#     'Yaponiya': 'Tokio'}
# a = input( " Davlatni nomini kiriting>>> ")
# b =  a.title()  
# if b in countries:
#     print (f" {b}nig poytaxti {countries[ b ]}")
# else:
#     print (f"{a.title()} bunday davlat bizning ro\'yxatimizda mavjud emas ")
    
#4 masala 
# taomlar = {
#     'Osh': 25000,
#     'Shashlik': 18000,
#     'Lagmon': 22000,
#     'Manti': 20000,
#     'Somsa': 8000,
#     'Sho\'rva': 15000,
#     'Chuchvara': 17000,
#     'Beshbarmoq': 30000,
#     'Norin': 28000,
#     'Dimlama': 24000
# }
# buyurtma = []

# for i in range(1,4):
#     a = input(f"{'i'}-taomni kiriting >>> ")
#     buyurtma.append(a.title())

# for taom in buyurtma:
#     if taom in taomlar:
#         print(f"{taom}ning narxi {taomlar[taom]} so'm")
#     else:
#         print(f"{taom} bizda yo'q")
    
