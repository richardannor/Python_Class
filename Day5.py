# #
# # state = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut"]
# #
# # print(len(state))
# #
# # for list in state:
# #     print(list, end=", ")
# #
# from pprint import pformat
#
# # score = [150, 349, 3324, 23, 485, 908, 8467]
# #
# # min_score = score[0]
# #
# # for item in score:
# #     if item < min_score:
# #         min_score = item
# #
# # print(min_score)
#
#
# # score = [150, 349, 3324, 23, 485, 908, 8467]
# #
# # min_score = score[0]
# # for item in score:
# #     if item < min_score:
# #         min_score = item
# #
# # print(min_score)
#
#
# # max_score = 0 # maximum score is 8467
# #
# # for i in score:
# #     print()
# #     if i < min_score:
# #         max_score = i
# #
# # print(max_score)
# # print(sum(score)) # sum
# # print(sum(score) / len(score))  # average
#
# total_Fizz = 0
# total_Buzz = 0
# total_FizzBuzz = 0
#
# for number in range(1, 101):
#     if number % 3 == 0 and number % 5 == 0:
#         print("FizzBuzz")
#         total_FizzBuzz = total_FizzBuzz + len("FizzBuzz")
#     elif number % 3 == 0:
#         print("Fizz")
#         total_Fizz = total_Fizz + len("Fizz")
#     elif number % 5 == 0:
#         print("Buzz")
#         total_Buzz = total_Buzz + len("Buzz")
#     else:
#         print(number)
#
# print(total_Fizz)
# print(total_Buzz)
# print(total_FizzBuzz)


import random
import string

print("Welcome to the PyPassword Generator")

letter = string.ascii_letters
# print(letter)
#
symbol = string.punctuation
# print(symbol)
#
number = string.digits
# print(number)

print("How many letters would you like in your password?")
number_letter = int(input())
letters = ''.join(random.choice(letter) for i in range(number_letter))

print("How many symbols would you like?")
number_symbol = int(input())
symbols = ''.join(random.choice(symbol) for s in range(number_symbol))

print("How many numbers would you like?")
number_numbers = int(input())
numbers = ''.join(random.choice(number) for n in range(number_numbers))

password = letters + symbols + numbers
list_password = list(password)
random.shuffle(list_password)
new_password = ''.join(list_password)


# print(letters)
# print(symbols)
# print(numbers)
print(password)
print(f"Your password is: {new_password}")






