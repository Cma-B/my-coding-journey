name = input("Enter your name: ")
city = input("Where do you live?")
if city.lower() == "stockholm":
  print(f"Hi {name},You live in the capital city of Sweden.")
else :
  print(f"Hi {name},{city} is a lovely place.")

age = int(input("Enter your age: "))
if age <13:
  print("Child")
elif age <20:
  print("Teenager")
elif age <65:
  print("Adult")
else:
  print("Senior")