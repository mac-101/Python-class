applications = [
    {"name": "David", "age": 15, "gender": "Male"},
    {"name": "Sarah", "age": 17, "gender": "Female"},
    {"name": "John", "age": 22, "gender": "Male"},
    {"name": "Mary", "age": 28, "gender": "Female"},
    {"name": "James", "age": 35, "gender": "Male"},
    {"name": "Grace", "age": 41, "gender": "Female"},
    {"name": "Michael", "age": 49, "gender": "Male"},
    {"name": "Patricia", "age": 54, "gender": "Female"},
    {"name": "Robert", "age": 62, "gender": "Male"},
    {"name": "Elizabeth", "age": 71, "gender": "Female"}
]

failed = []
successful = []

engineer = []
customer_care = []
admin = []
security = []


def filter_application():
    for x in applications:
        if x["age"] < 18 or x["age"] > 50:
            failed.append(x)
        else:
            successful.append(x)

    for x in successful:
        if x["gender"] == "Male" and x["age"] < 25:
            customer_care.append(x)

        elif x["gender"] == "Female" and x["age"] <= 31:
            customer_care.append(x)

        elif x["gender"] == "Male" and x["age"] <= 45:
            engineer.append(x)

        elif x["gender"] == "Female":
            admin.append(x)

        elif x["gender"] == "Male":
            security.append(x)

    print("engineers =", engineer)
    print("customer cares =", customer_care)
    print("admins =", admin)
    print("security =", security)
    
    

    
filter_application()