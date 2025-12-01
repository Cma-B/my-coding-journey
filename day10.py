import os 
print("Website Checker\n")

site1 = input("Enter website 1: ")
site2 = input("Enter website 2: ")
site3 = input("Enter website 3: ")
print("\nCheking websites ....\n")

os.system("ping -c 2 " + site1)
print("✔ Done Checking ", site1,"\n")
print("-----------------------")

os.system("ping -c 2 " + site2)
print("✔ Done Checking", site2, "\n")
print("----------------------")

os.system("ping -c 2 " + site3)
print("✔ Done Checking", site3, "\n")


