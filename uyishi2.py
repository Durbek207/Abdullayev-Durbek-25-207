balans = 10000  
pin = "1234"
kiritilgan_pin = input("PIN kiriting: ")

if kiritilgan_pin == pin:
    print("Xush kelibsiz!")
    print("1. Balansni ko'rish")
    print("2. Pul yechish")
    print("3. Pul qo'yish")
    print("4. Chiqish")
    tanlov = input("Tanlov kiriting (1-4): ")

    if tanlov == "1":
        print("Sizning balansingiz:", balans)

    elif tanlov == "2":
        summa = int(input("Necha pul yechasiz? "))
        if summa <= balans:
            balans = balans - summa
            print("Pul yechildi. Yangi balans:", balans)
        else:
            print("Balans yetarli emas!")

    elif tanlov == "3":
        summa = int(input("Necha pul qo'yasiz? "))
        if summa > 0:
            balans = balans + summa
            print("Pul qo'yildi. Yangi balans:", balans)
        else:
            print("Noto'g'ri summa!")

    elif tanlov == "4":
        print("Chiqdingiz!")

    else:
        print("Noto'g'ri tanlov!")

else:
    print("PIN noto'g'ri!")
