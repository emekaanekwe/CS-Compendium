import os

if os.path.isfile("card-descriptions.csv") == False:
    raise FileNotFoundError("card-descriptions.csv file not found")
print("step two")
try:
    with open("card-descriptions.csv", "r") as f:
        print("found")
except FileNotFoundError:
    print("not found")


    

print("passed")
file_check = os.path.isfile("card-descriptions.csv")

print(type(os.path.isfile("carddescriptions.csv")))