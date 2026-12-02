#1 masala 
# name = " yoqtirgan filmingizni nomini kiriting"
# name+="\nAgar dasturni toxtatmoqchi bolsangiz stop sozini kiriting >>>"
# result = ''
# while result != 'stop':
#     result = input(name)
#     if result != 'stop':
#         print ( f"sizni yoqtirgan filmingiz {result.title()}" )
        
#2 masala 
age = " Hurmatli foydalanuvchi yoshingizni kiriting"
age += " Agar dasturni to\'xtatmoqchi bo\'sangiz quit yoki exitni kiriting>>>"
result = ''
while result != 'stop' or result != 'quit':
    result = input (age)
    if result == 'quit' or result == 'exit':
        break

    result = int(result)
    if 0 < result and result < 7:
        print ( " chipta narxi 2000 sum ")
    elif 7<=result and result <= 18:
        print ( " chipta narxi 3000sum ")
    elif 19 <= result and result <= 65:
        print ( " chipta narxi 10000 sum")
    elif 65 < result :
        print( "chipta bepul")    
    else :
        print ( " yoshingizni togri kiriting ")
