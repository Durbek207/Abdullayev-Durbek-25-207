# if1
# x = int(input("Sonni kiriting: "))
# if x > 0:
#     x += 1
# print(x)


# if2
# x = int(input("Sonni kiriting: "))
# if x > 0:
#     x += 1
# else:
#     x -= 2
# print(x)




# if3
# x = int(input("Sonni kiriting: "))
# if x > 0:
#     x += 1
# elif x < 0:
#     x -= 2
# else:
#     x = 10
# print(x)





# if4
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# count = 0
# if a > 0: count += 1
# if b > 0: count += 1
# if c > 0: count += 1

# print("Musbatlar soni:", count)




# if5
# a = int(input("a = "))
# b = int(input("b = "))
# c = int(input("c = "))

# musbat = 0
# manfiy = 0

# if a > 0: musbat += 1
# else: manfiy += 1

# if b > 0: musbat += 1
# else: manfiy += 1

# if c > 0: musbat += 1
# else: manfiy += 1

# print("Musbat:", musbat)
# print("Manfiy:", manfiy)





# if6
# a = int(input("a = "))
# b = int(input("b = "))

# if a > b:
#     print("Kattasi:", a)
# else:
#     print("Kattasi:", b)




# if7
# a = int(input("a = "))
# b = int(input("b = "))

# if a < b:
#     print(1)  
# else:
#     print(2)  





# if8
# a = int(input("a = "))
# b = int(input("b = "))

# if a > b:
#     print(a, b)
# else:
#     print(b, a)




# if9
# A = float(input("A = "))
# B = float(input("B = "))

# if A < B:
#     A, B = B, A   

# print("A =", A, "B =", B)





# if10
# A = int(input("A = "))
# B = int(input("B = "))

# if A != B:
#     s = A + B
#     A = s
#     B = s
# else:
#     A = 0
#     B = 0

# print("A =", A, "B =", B)








# if11
# A = int(input("A = "))
# B = int(input("B = "))

# if A != B:
#     mx = max(A, B)
#     A = mx
#     B = mx
# else:
#     A = 0
#     B = 0

# print("A =", A, "B =", B)








# if12
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# if A <= B and A <= C:
#     print(A)
# elif B <= A and B <= C:
#     print(B)
# else:
#     print(C)




#if13
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# if (A <= B <= C) or (C <= B <= A):
#     print(B)
# elif (B <= A <= C) or (C <= A <= B):
#     print(A)
# else:
#     print(C)




# if14
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# if A <= B and A <= C:
#     smallest = A
# elif B <= A and B <= C:
#     smallest = B
# else:
#     smallest = C
# if A >= B and A >= C:
#     largest = A
# elif B >= A and B >= C:
#     largest = B
# else:
#     largest = C
# print(smallest, largest)



# if15
# A = int(input("A ni kiriting: "))
# B = int(input("B ni kiriting: "))
# C = int(input("C ni kiriting: "))
# sumAB = A + B
# sumAC = A + C
# sumBC = B + C
# if sumAB >= sumAC and sumAB >= sumBC:
#     print(A, B)
# elif sumAC >= sumAB and sumAC >= sumBC:
#     print(A, C)
# else:
#     print(B, C)



# if16
# A = int(input("A: "))
# B = int(input("B: "))
# C = int(input("C: "))
# if A < B and B < C:
#     print(A*2, B*2, C*2)
# else:
#     print(-A, -B, -C)






# if17
# A = int(input("A: "))
# B = int(input("B: "))
# C = int(input("C: "))
# if A > B and B > C:
#     print(A*2, B*2, C*2)
# else:
#     print(-A, -B, -C)





# if18
# A = int(input("A: "))
# B = int(input("B: "))
# C = int(input("C: "))
# if A == B and B != C:
#     print(3)
# elif A == C and A != B:
#     print(2)
# elif B == C and B != A:
#     print(1)
# else:
#     print(0)





# if19
# A = int(input("A: "))
# B = int(input("B: "))
# C = int(input("C: "))
# D = int(input("D: "))
# if A == B == C and D != A:
#     print(4)
# elif A == B == D and C != A:
#     print(3)
# elif A == C == D and B != A:
#     print(2)
# elif B == C == D and A != B:
#     print(1)





# if20
# A = int(input("A: "))
# B = int(input("B: "))
# C = int(input("C: "))
# if abs(A - B) < abs(A - C):
#     print(B, abs(A - B))
# else:
#     print(C, abs(A - C))





# if21
# X = int(input("X: "))
# Y = int(input("Y: "))
# if X == 0 and Y == 0:
#     print(0)
# elif X == 0:
#     print(1)
# elif Y == 0:
#     print(2)
# else:
#     print(3)






# if22
# X = int(input("X: "))
# Y = int(input("Y: "))
# if X > 0 and Y > 0:
#     print("1-chorak")
# elif X < 0 and Y > 0:
#     print("2-chorak")
# elif X < 0 and Y < 0:
#     print("3-chorak")
# elif X > 0 and Y < 0:
#     print("4-chorak")







# if23 
# x1 = int(input("x1: "))
# y1 = int(input("y1: "))
# x2 = int(input("x2: "))
# y2 = int(input("y2: "))
# x3 = int(input("x3: "))
# y3 = int(input("y3: "))
# if x1 == x2:
#     x4 = x3
# elif x1 == x3:
#     x4 = x2
# else:
#     x4 = x1
# if y1 == y2:
#     y4 = y3
# elif y1 == y3:
#     y4 = y2
# else:
#     y4 = y1
# print(x4, y4)