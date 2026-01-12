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





for i in range(1, 5):      
    for j in range(1, 5):  
        if i == 1 or i == 4:
            print("#", end=" ")
        else:
            if j == 1 or j == 4:
                print("#", end=" ")
            else:
                print("*", end=" ")
    print()







