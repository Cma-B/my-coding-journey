items = []
print("Add anything to the list. Type 'DONE' to stop.\n")

while True:
  thing = input("Add item: ").strip()
  if thing.lower() == "done":
      break 
  items.append(thing)

print("\nYour list:")
for x in items:
   print("-", x)
