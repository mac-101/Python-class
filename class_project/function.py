'''
take in input of numbers:
a =
b =

then if a > b do a / b
if b > a do a^-b
if a==b do a * b
'''


def calc(a,b):
    if a > b:
        return a / b
    elif b > a:
        return a ** -b
    elif a == b:
        return a * b