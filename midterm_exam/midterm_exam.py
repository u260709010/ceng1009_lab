# def interleaveString(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveString("ABC", "123"))





# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result = result * i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))





# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed:", passed)
# print("Failed:", failed)
#
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average:", total / count)





# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
#
# a = 3
#
# list1 = [1, 2, 3]
#
# list2 = list1
#
# list3 = list1[:]
#
# b = modify(a, list1)
#
# list2[1] = a + b
#
# list3.append(b)
#
# print(a, b)
# print(list1)
# print(list2)
# print(list3)



