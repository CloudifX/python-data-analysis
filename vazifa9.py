# 1 masala 
# otam  = {'ismi':'akbarali', 'yoshi':'49' , 'kasbi':'enginer'}
# onam = {'ismi': 'klara', 'yoshi':'49', 'kasbi':'uy bekasi'}
# akam  = {'ismi': 'shoxrux', 'yoshi':'26', 'kasbi':'bughalter'}
# print(f"""{otam['ismi']}, {otam['yoshi']}, {otam['kasbi']}
# {akam['ismi']}, {akam['yoshi']}, {akam['kasbi']}
# {onam['ismi']}, {onam['yoshi']}, {onam['kasbi']}""")


#2 masala
# favourites = {'dadam':'manti', 'onam':'osh', 'akam':'shashlik', 'man':'qozonkabob'}
# print(f"""dadam {favourites['dadam']}ni, onam {favourites['onam']}ni,
#     akam {favourites['akam']}ni , man esa {favourites['man']} yaxsi ko\'raman""")


#3 masala
# names = {'integer':'butun sonlar','integer': 'butun sonlar',
#     'float': 'o\'nlik (haqiqiy) sonlar',
#     'string': 'matn turi',
#     'boolean': 'mantiqiy qiymat (True yoki False)',
#     'list': 'ro\'yxat (o\'zgaruvchilar to\'plami)',
#     'tuple': 'o\'zgarmas ro\'yxat',
#     'set': 'takrorlanmaydigan elementlar to\'plami',
#     'dictionary': 'kalit-qiymat lug\'ati',
#     'if': 'shart operatori',
#     'elif': 'aks holda agar',
#     'else': 'aks holda',
#     'for': 'takrorlash sikli',
#     'while': 'shartli sikl',}

# print(f"""{names['integer']}, {names['float']}
# {names['string']}, {names['boolean']}
# {names['list']}, {names['tuple']}
# {names['set']}, {names['dictionary']}
# {names['if']}, {names['elif']}
# {names['else']}, {names['for']}
# {names['while']}""")

#4 masala
# names = {'integer':'butun sonlar','integer': 'butun sonlar',
#     'float': 'o\'nlik (haqiqiy) sonlar',
#     'string': 'matn turi',
#     'boolean': 'mantiqiy qiymat (True yoki False)',
#     'list': 'ro\'yxat (o\'zgaruvchilar to\'plami)',
#     'tuple': 'o\'zgarmas ro\'yxat',
#     'set': 'takrorlanmaydigan elementlar to\'plami',
#     'dictionary': 'kalit-qiymat lug\'ati',
#     'if': 'shart operatori',
#     'elif': 'aks holda agar',
#     'else': 'aks holda',
#     'for': 'takrorlash sikli',
#     'while': 'shartli sikl',}
# a = input ( " tarjimasini bilmoqchi bolgan pyhton atamasini kiriting>>> ")
# if a.lower() in names :
#     print (f" {a.title()} atamasi {names[a.lower()]} degani ")
# else :
#     print (f" {a.title()} atamasi bu dasturga kiritilmagan ")
a = int(input('sonni kriting'))
n = int(input('sonni kiriting'))
s=1

for i in range(1,n+1):
    daraja=a**i
    s+=daraja
print(daraja)
    
print(s)
    