# def qoshish(a, b):
#     return a + b

# def ayirish(a, b):
#     return a - b

# def kopaytma(a, b):
#     return a * b

# def bolish(a, b):
#     return a / b


# a = int(input("a: "))
# amal = input("amal: ")
# b = int(input("b: "))

# natija = 0
# if amal == "+":
#     natija = qoshish(a, b)
# elif amal == "-":
#     natija = ayirish(a, b)
# elif amal == "*":
#     natija = kopaytma(a, b)
# elif amal == "/":
#     natija = bolish(a, b)
# else:
#     natija = "Bunday amal mavjud emas"
    
# print(natija)    


parol = 1234

Balance = 5600


def menuPrint(menu):
    i = 1
    for item in menu:
        print(f"{i}-{item}")
        i += 1

def balanceShow():
    print(f"Sizning xisobingizda: {Balance} so'm bor")
    davomEtish()

def yechibOlishShow(s, matn):
    print(f"Siz: {s} so'm {matn}")

def davomEtish():
    print("Davom etishni xoxlaysizmi:")
    s = inputValue("(ha/yoq)")
    if s == "ha":
        menuTanlov()
    return 



def pulYechish():

    global Balance

    while True:
        sum = float(inputValue("Summa"))
        if Balance > sum:
            Balance -= sum
            yechibOlishShow(sum, "yechib oldingiz")
            balanceShow()
            davomEtish()
            break
        else:
            print("Xisobingida mablag' yetarli emas")
            balanceShow()


def menuTanlov():
    asosiyMenu = ["Balance", "Naqt pul olish", "To'lovlar", "SMS xaranoma", "Parolni o'zgartirish", "Chiqish"]
    menuPrint(asosiyMenu)
    tanlov = int(inputValue("Menu"))
    if tanlov == 1:
        balanceShow()
    elif tanlov == 2:
        pulYechish()
    
        


def inputValue(mant):
    p = input(f"{mant} kiriting: ")
    return p



def checkParol():

    limit = 3
    while limit > 0:
        passw = int(inputValue("Parol"))
        if passw == parol:
            menuTanlov()
            break
        limit -= 1


def runApp():

    checkParol()

runApp()