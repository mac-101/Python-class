import csv
import os

filename = input("enter file name : ")

if not filename.endswith(".csv"):
    filename +=".csv"
    
if os.path.exists(filename):
    print("file existing")
else:
    print("file does not exist. creatinf file")
    
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "age", "gender"])
        
name = input("enter your name: ")
age = input("enter your age: ")
gender = input("enter your gender: ")

with open(filename, "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, age, gender])
    
print("information successfully written to the csv file")