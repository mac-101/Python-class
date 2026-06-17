db_config = {
    "host": "db.techrise.ng",
    "port": 5432,
    "name":"analytics_db",
    "max_connections": 50
}

db_config = {
    "host": ["db.techrise.ng", "chidindu"],
    "port": [5432,4767],
    "name":["analytics_db","python_db"],
    "max_connections": [50, 60]
}

# printing items from the value section of a dictionary

for key, value  in db_config.items():
    for x in value:
        print( x)
        
        

count = 1
ages = []

while count <= 5:
    user_age = input("how old are you?: ").strip()
    if user_age.isdigit():
        ages.append(user_age)
        count += 1
    else:
        print("write your age in figure")
    break
    
print(ages)
for age in ages:
    print(f"i am {age} years old")
    
    

# pipeline_stages = ['ectract','transform','validate','load']
# failed_stage = 'validate'

# for stage in pipeline_stages:
#     print(f"running tage: {stage}")
#     if stage == failed_stage:
#         print(f"failure at stage '{stage}'. stopping pipeline,")
#         break
    
# records = [
#     {"id":1 , "value":500},
#     None,
#     {"id":3, "value": 750},
#     None,
#     {"id":5, "value": 300}, 
#     {"id":6, "value": 300},
#     {"id":7, "value": 300},
#     {"id":8, "value": 300},
# ]

# successful = []

# total = 0
# for record in records:
#     if record is None:
#         print("Skipping null record ...")
#         continue
#     successful.append(record["value"])        

# for x in successful:
#     print(x)