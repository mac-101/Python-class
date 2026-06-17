users = {
    "ada" : "1234",
    "glory" : "3726",
    "jack" : "5378",
    "glory" : "6543"
}

user_name = input("user name: ")
password = input("enter password: ")

for key, value in users.items():
    if user_name == key and password == value:
        print("login successful")
        break
else:
    print("invalid username or password")