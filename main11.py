# name = input("Ismingizni kiriting: ")
# if name == "Elyor":
#     print(f"Salom {name} men seni tanidim")
# else:
#     print(f"{name} bu insonni tanimayman" )




# son = int(input("Qiymat kiriting: "))
# natija = son % 10
# natija1 = son // 10
# if natija > natija1:
#     print("osish")
   

    

# sum = int(input("Qiymat kiriting: "))
# sum1 = 13000
# natija = sum > sum1
# if natija:
#     print("Moshina sotib olaman")






# jon = int(input("Qiymat kiriting: "))
# if jon > 1:
#     jon = 0
#     print( f"Oyinni davom ettiring {jon}%")
# else :
#     print(f"Game over {jon}%")






# sum = int(input("Qiymat kiriting: "))
# sum1 = sum // 12100
# if sum1 >= 10000:
#     print("Noutbook sotib olamiz")
# else:
#     print("Pulingiz yetmaydi")




son = int(input("Son kiriting: "))

if son % 3 == 0 and son % 5 == 0:
    print("fizzbess")
elif son % 3 == 0:
    print("fiiz")
elif son % 5 == 0:
    print("bess")
else:
    print(son)