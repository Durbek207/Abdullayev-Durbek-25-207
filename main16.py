# n = int(input("n: "))

# for i in range(70, n):
#     k = i
#     while k > 0:
#         q = k % 10
#         if q == 7:
#             print(i)
#             break
#         k //= 10   







# import math

# n = int(input("n: ")) 

# sanoq = 0
# for i in range(2, n):
#     check = True
#     for j in range(2, int(math.sqrt(i))):
#         sanoq += 1
#         if i % j == 0:
#             check = False
#             break
#     if check:
#         print(i) 
# print(f"tub sonlar soni: {sanoq}")









# for i in range(1, 6):
#     for j in range(1, 6):
#         if j == 1:
#             print("#", end=" ")
#         else:
#             print("*", end=" ")
#     print()            





# for i in range(1, 5):
#     for j in range(1, 5):
#         if j == 1:
#             print("#", end=" ")
#         else:
#             if i == 1:
#                 print("#", end=" ")
#             else:
#                 print("*", end=" ")
#     print()





# for i in range(1, 5):         
#     for j in range(1, 5):      
#         if i == 1:
            
#             print("#", end=" ")
#         else:
           
#             if j == 1 or j == 4:
#                 print("#", end=" ")
#             else:
#                 print("*", end=" ")
#     print()





# for i in range(1, 5):      
#     for j in range(1, 5):  
#         if i == 1 or i == 4:
#             print("#", end=" ")
#         else:
#             if j == 1 or j == 4:
#                 print("#", end=" ")
#             else:
#                 print("*", end=" ")
#     print()







# for i in range(5):
#     for j in range(4):
#         if i % 2 == 1 and j in (1, 2):
#             print("*", end=" ")
#         else:
#             print("#", end=" ")
#     print()








# for i in range(5):
#     for j in range(5):
#         if i in (1, 3) and j in (1, 3):
#             print("0", end=" ")
#         else:
#             print("#", end=" ")
#     print()











# for i in range(5):
#     for j in range(5):
#         if i == j:
#             print("0", end=" ")
#         else:
#             print("*", end=" ")
#     print()




# n = 5

# for i in range(n):
#     for j in range(n):
#         if j > i:
#             print("*", end=" ")
#         else:
#             print(0, end=" ")
#     print()




# n = 5

# for i in range(n):
#     for j in range(n):
#         print((i + j) % 2, end=" ")
#     print()





# n = 5

# for i in range(n):
#     for j in range(n):
#         if i == j or i + j == n - 1:
#             print(0, end=" ")
#         else:
#             print(1, end=" ")
#     print()



# n = 5

# for i in range(n):
#     for j in range(n):
#         if i == 2 and j == 2:
#             print(0, end=" ")
#         elif i == 2 or j == 2:
#             print(1, end=" ")
#         else:
#             print(0, end=" ")
#     print()






# num = 1

# for i in range(4):
#     for j in range(4):
#         print(num, end=" ")
#         num += 1
#     print()





# num = 1
# for i in range(5):
#     row = []
#     for j in range(5):
#         if num % 5 == 0:
#             row.append(f"*{num}*")
#         else:
#             row.append(str(num))
#         num += 1
#     print(row)






# num = 1
# for i in range(5):
#     row = []
#     for j in range(5):
#         if 11 <= num <= 15:
#             row.append(f"[{num}]")
#         else:
#             row.append(str(num))
#         num += 1
#     print(row)





# n = 1
# for i in range(5):
#     for j in range(5):
#         print(f"{n:3}", end=" ")
#         n += 1
#     print()





# num = 1
# for i in range(4):
#     for j in range(4):
#         print(f"{num:3}", end=" ")
#         num += 2
#     print()





# for i in range(1, 26):
#     print(f"{i:3}", end=" ")
#     if i % 5 == 0:
#         print()





# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()






# for i in range(1, 6):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()




# for i in range(1, 6):
#     for j in range(i):
#         print(i, end=" ")
#     print()






for i in range(1, 6):
    for j in range(1, 6):
        if (
            j == 1 or j == 5 or
            (i == 2 and (j == 2 or j == 4)) or
            (i == 3 and j == 3)
        ):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()