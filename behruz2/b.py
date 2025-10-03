son=input("son kiriting: ")
son1=input("son kiriting: ")
if son > son1:
    print(f"{son} katta, {son1} kichik")
elif son < son1:
    print(f"{son1} katta, {son} kichik")
else:
    print("ikkasa son teng")
yosh=int(input("yoshingiz nechida: "))
if yosh >= 18:
    print("sizga kirish mumkin")
else:
    print("sizga kirish mumkin ")
son2=int(input("Birinchi sonni kiriting: "))
son3=int(input("Ikkinchi sonni kiriting: "))
print(son2 > 0 and son3 > 0)
ism=input("Ismingizni kiriting: ")
yosh=int(input("Yoshingizni kiriting: "))
if ism=="ali" and yosh==18:
    print("Xush kelibsiz ali ")
else:
    print("malumotlar xato")

son4=int(input("1-sonni kiriting: "))
son5=int(input("2-sonni kiriting: "))
son6=int(input("3-sonni kiriting: "))
urtacha=(son4+son5+son6)/2
print(f"Uch sonning o'rtachasi {urtacha} ga teng")