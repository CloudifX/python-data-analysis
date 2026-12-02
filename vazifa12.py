
#1 va 2 masalalar
# einstein = {
#     "ismi": "Albert Einstein",
#     "tugilgan_yili": 1879,
#     "tugilgan_joyi": "Germaniya",
#     "kasbi": "Fizik",
#     "mashhur_ishi": "Nisbiylik nazariyasi",
#     "vafot_yili": 1955
# }

# jobs = {
#     "ismi": "Steve Jobs",
#     "tugilgan_yili": 1955,
#     "tugilgan_joyi": "AQSH",
#     "kasbi": "Tadbirkor",
#     "mashhur_ishi": "Apple kompaniyasi asoschisi",
#     "vafot_yili": 2011
# }

# temur = {
#     "ismi": "Amir Temur",
#     "tugilgan_yili": 1336,
#     "tugilgan_joyi": "Shahrisabz",
#     "kasbi": "Sarkarda va davlat arbobi",
#     "mashhur_ishi": "Temuriylar imperiyasini barpo qilgan",
#     "vafot_yili": 1405
# }

# musk = {
#     "ismi": "Elon Musk",
#     "tugilgan_yili": 1971,
#     "tugilgan_joyi": "Janubiy Afrika",
#     "kasbi": "Tadbirkor va muhandis",
#     "mashhur_ishi": "Tesla va SpaceX asoschisi",
#     "vafot_yili": "Tirik"
# }
# einstein["kitob"] = "Relativity: The Special and the General Theory"
# jobs["kitob"] = "Steve Jobs (Walter Isaacson)"
# temur["kitob"] = "Temur tuzuklari"
# musk["kitob"] = "Elon Musk (Walter Isaacson)"


# mashhurlar = [ einstein, jobs ,temur, musk ]
# for i in mashhurlar:
#     print ( f"{i['ismi'].title(),} ")
#     print(f"Kasbi: {i['kasbi']}")
#     print(f"Mashhur ishi: {i['mashhur_ishi']}")
#     print(f"ku haqida yozilgan mashhur kitob nomi: {['kitobi']}")
#     print("-" * 50)

#3 masala
# dostlarim ={}
# for i in range (3):
#     fname = input ( f" {i+1} ismingni kirit>>>").title()
#     movie = input( f"{fname} sevimli filimingni kirit>>>")
#     dostlarim[fname] = [movie]
# print("\nNatija:")
# for fname, movie in dostlarim.items():
#     print(f"{fname} ning sevimli filmi: {movie}")

#4 masala

uzbekiston = {
    "davlat_nomi": "O'zbekiston",
    "poytaxti": "Toshkent",
    "aholisi": "36 milliondan ortiq",
    "maydoni": "448 978 kv.km",
    "rasmiy_tili": "O'zbek tili",
    "dini": "Islom"
}

aqsh = {
    "davlat_nomi": "Amerika Qo'shma Shtatlari",
    "poytaxti": "Vashington",
    "aholisi": "330 milliondan ortiq",
    "maydoni": "9 833 520 kv.km",
    "rasmiy_tili": "Ingliz tili",
    "dini": "Xristianlik"
}

yaponiya = {
    "davlat_nomi": "Yaponiya",
    "poytaxti": "Tokio",
    "aholisi": "125 million atrofida",
    "maydoni": "377 975 kv.km",
    "rasmiy_tili": "Yapon tili",
    "dini": "Sintoizm va Buddizm"
}

germaniya = {
    "davlat_nomi": "Germaniya",
    "poytaxti": "Berlin",
    "aholisi": "84 million atrofida",
    "maydoni": "357 022 kv.km",
    "rasmiy_tili": "Nemis tili",
    "dini": "Xristianlik"
}

turkiya = {
    "davlat_nomi": "Turkiya",
    "poytaxti": "Anqara",
    "aholisi": "85 million atrofida",
    "maydoni": "783 562 kv.km",
    "rasmiy_tili": "Turk tili",
    "dini": "Islom"
}

countries = [uzbekiston, aqsh, yaponiya, germaniya, turkiya ]

for country in countries:
    print("\nDavlat haqida ma'lumot:")
    for key, value in country.items():
        print(key + ":", value)
