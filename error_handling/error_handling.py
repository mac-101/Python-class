# """
#     Types of error
# """

# no = (input("Place a number : "))
# divisor = (input("Place a divisor : "))

# try: 
#     print(no / divisor)
    
# except ValueError:
#     print("zero cant divide")
# except TypeError:
#     print("invalid digit")
    

no = [67, 78, 34, 55, 33, 44]

x = (input("pick a number : "))

# match x:
#     case 1:
#         print("mugu")
#     case 2:
#         print("moda fucker")
#     case 3:
#         print("hello beauty")

try:
    y = int(x)
    for nos in no:
        added = nos + y
        print(added)
except TypeError:
    print(x)