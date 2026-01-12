# Balance = 5600

# def inputValue(str):
#     x = input(f"{str} kiriting: ")
#     return x

# def asosiyMenu():
#     menu = ["Balance", "Naqt pul olish", "To'lovlar", "SMS xabarnomasi", "Parolni o'zgaritish"]

#     print("---Xush kelipsiz---")

#     menuPrint(menu)
#     tanlovMenu = int(inputValue("Menu"))
#     if tanlovMenu == 1:
#         BalanceShow(Balance)
        

# def BalanceShow(balance):
#     print(f"Balance: {balance}")


# def menuPrint(m):

#     for i in range (len(m)):
#         print(f"{i+1}-{m[i]}")



# def checkPass():
#     parol = 1234
#     p = int(inputValue("Parol"))
#     if parol == p:
#         asosiyMenu()
#     else:
#         print("Error password")


# def runApp():
#     checkPass()
# runApp()


parol = 1234
Balance = 5600

def inputValue(matn):
    x = input(f"{matn} kiriting: ")
    return x


def menuPrint(menu):
    for item in range(len(menu)):
        print(f"{item + 1}-{menu[item]}")


def showBalance(balance):
    print(f"Sizning xisobingizda {balance} so'm bor ")

def Soliqlar():
    menuSolqi = ["Daromat", "QQS", "Acssess", "Mol-mulk", ]
    menuPrint(menuSolqi)

def Komunallar():
    menuKomunal = ["Gaz", "Suv", "Swet", "Chiqindi", ]
    menuPrint(menuKomunal)



def tolovlar():
    menu = ["Soliq", "Komunal", "Mobile", "Internet", ]
    menuPrint(menu)
    tanlovTolovlar = int(inputValue("Menu"))
    if tanlovTolovlar == 1:
        Soliqlar()
    elif tanlovTolovlar == 2:
        Komunallar()


def pulYechish(balance):
    sum = float(inputValue('Summa'))
    if balance >= sum:
        print(f"Siz {sum} so'm yechib oldingiz")
        return balance - sum
    else:
        print(f"Sizning xisobingizda mablag' yetarli emas")
        showBalance(Balance)



def assoiyMenu():
    menu = ["Balance", "Naqt pul olish", "To'lovlar", "SMS xabarnomasi", "Parolni o'zgartirish", "Chiqish"]
    menuPrint(menu)

    tanlovMenu = int(inputValue("Menu"))
    if tanlovMenu == 1:
        showBalance(Balance)
    elif tanlovMenu == 2:
        pulYechish(Balance)



def checkPassword():
    p = int(inputValue("Parol"))
    if p == parol:
        assoiyMenu()
    else:
        print("Parol xato")

def runApp():
    # print("Dastur ishga tushdi...")
    checkPassword()

runApp()