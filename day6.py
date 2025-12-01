import os
host = input("Enter a website address (exampel: google.com):")
print("Checking connection to", host, "...\n")
os.system("ping -c 4 " + host)
