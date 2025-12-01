import os
site = input("Enter a website to check: ")

result = os.popen("ping -c 2 "+ site).read()
f = open("result_simple.txt", "a")
f.write("\n--- Checking " + site + " ---\n")
f.write(result)
f.close()
print(result)

print("Done! Result saved in result_simple.txt")