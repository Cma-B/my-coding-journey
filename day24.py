names = []
print("Enter names and type 'stop' to finish :")

while True:
  name = input("> ").strip()
  if name.lower() == "stop":
    break
  names.append(name)

print("\nYou entered: ")
for name in names:
  print(f"- {name}")
  
