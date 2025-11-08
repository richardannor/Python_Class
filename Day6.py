# i = 1 # This is the condition
#
# while i < 6:
#     print(i)
#     i = i + 1
#     if i == 3:
#         break
#     i = i + 1
#

# i = 0
# while i < 6:
#     i = i + 1
#     # print(i)
#     if i == 3:
#         continue
#     print(i)

# i = 1
# while i < 6:
#     print(i)
#     i = i + 1
# else:
#     print("i is no longer less than 6")

# def greet():
#     print("Hello World!!")
#
# greet()

# temp1 = 77
# celsius1 = (temp1 -32) * 5 / 9
# print(celsius1)
#
# def fahrenhiet_to_celcius(fahrenhiet):
#     return (fahrenhiet - 32) * 5 / 9
#
# celsius2 = fahrenhiet_to_celcius(77)
# print(celsius2)
# print(fahrenhiet_to_celcius(89))

# def my_function(name):
#     print("Hello", name)

# def my_function(country = "Norway"):
#     print("I am from", country)
#
# # print(my_function("Sweden"))
# my_function("Ghana")

# my_function("Emily")
# my_function("Kofi")

fruits = ["Apple", "Mango", "Banana", "Pear"]
def my_fruit():
    for fruit in fruits:
        return fruits

new_list = my_fruit()
new_list.extend(["Orange", "Strawburry"])
print(new_list)
print(new_list[4])

def my_function2():
    return (12, 2)
x, y = my_function2()
print(f"x: {x}")
print(f"y: {y}")

def my_function3(name, /):
    print("Hello", name)

my_function3("KK")

def something(*, name):
    print("Hello", name)

something(name="KBN")

def my_function4(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)

my_function4("Emil", "Tobias", "Linus")