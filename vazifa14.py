
# print("Kiritilgan sonning kvadratini chiqaruvchi dastur") 
# savol = 'Istagan soningizni kiriting '
# savol+="(Dasturni tugatish uchun exitni kiriting)"

# c = ""

# while c.lower() != "exit":

#     c = input(savol)

#     if c.lower() != "exit":
#         a = float(c)
#         print(c** 2)

# print("Dastur tugatildi")

#1 masala 
print ('Kalkulyator')
while True :
    a = input ('a sonini kiriting')
    if a.lower()== 'exit':
        break
    a= float(a)
    b = input('b sonini kiriting')
    if b.lower() == 'exit':
        break 
    b=float(b)
    d= input ('ishorani kiriitng (+,-,*,/)')
    if d.lower() =='exit':
        break
    if d=="+":
        print(a+b)
    elif d=="-":
        print(a-b)
    elif d=="/" and  b!=0:
        print(a/b)
    elif d=="/" and b==0:
        print("Sonni 0 ga bolish mumkinmas ahmoq")
    else:
        print("Notogri ishora kiritding ahmoq")
print("Dastur tugatildi")    