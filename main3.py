# string
# name = "Ali"
# print(type(name))

# int
# age = 34
# print(type(age))

#floot
# pi = 3.14
# print(type(pi))

#bool
# isChecked = False
# print(type(isChecked))




# number1 = int(input("Number1: "))
# number2 = int(input("Number2: "))
# number3 = int(input("Number3: "))

# sum = number1 + number2 + number3
# mid = sum / 3
# print(mid)




# summa = 560000
# tel =  (input("Telifon raqamingizni kiriting: "))
# summa1 = int(input("Summani kiriting: ") )

# jami = summa - summa1 
# print(f'{tel} sizning nomeringizga {summa1} tolov qilindi {jami} shuncha summa qoldi' )  



# Nodir = int(input("Nodir Summa kiriting: "))
# Behod = int(input("Behzod Summa kiriting: "))
# Kamol = int(input("Kamol Summa kiriting: "))
# sovga = int(input("Sovga narxini kiriting: "))
# jami = Nodir + Behod + Kamol
# print(jami > sovga , f'Sizdagi yigilgan summa: {jami} ')







masofa1 = int(input("Kilometr kiriting: "))  
benzin1 = float(input("Benzin kiriting: "))    


benzin_har_km = benzin1 / masofa1


masofa2 = int(input("Masofani kiriting: ")) 

benzin2 = benzin_har_km * masofa2

print( f" {masofa2} km uchun kerak bo'ladigan benzin miqdori: ", benzin2, "litr")
 