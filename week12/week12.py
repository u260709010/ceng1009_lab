# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# combine_lists([1, 2, 3, 4,], ["red", "green", "yellow"])





# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1, 2, 3, 4, 5]
# b = [4, 5, 6, 7, 8, 9]
# print_common_elements(a, b)





# def check_palindrome(a_list):
#     reserved_list = []
#     for elem in a_list:
#         reserved_list.insert(0, elem)
#     if a_list == reserved_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1, 2, 3, 2, 1]
# b = [4, 5 ,6]
#
# check_palindrome(a)
# check_palindrome(b)





# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [10, 3, 8, 10, 2]
# b = [10]
#
# print(second_largest(a))
# print(second_largest(b))





# def filter_range(a_list):
#     result = []
#     for i in a_list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
#
# a = [5, 10, 25, 50, 51, 33, 8]
# print(filter_range(a))