x = 5
def income_after_tax(x):
    tax = 10
    if x > 10000:
        tax = 20
    if x > 50000:
        tax = 30
    return x - (x * tax / 100)
    
firt = income_after_tax(9900)
second = income_after_tax(10009)

# print(firt, second)
