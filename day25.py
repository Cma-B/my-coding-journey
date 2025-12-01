fruits = ["Apple","Banana", "Orange"]
print(fruits)
print(fruits[0])
print(fruits[1])
print(fruits[2])
fruits.append("mango")
print(fruits)
fruits.remove("Banana")
print(fruits)
print(len(fruits))
for f in fruits:
  print(f"I like {f}")
names = []

while True:
 name = input("Enter a name. type 'done' when it is finished.: ")
 if name.lower()=="done":
   break
 names.append(name)

print(names)

todos = []
print("\n Enter your to do list. Type 'stop' to finish. ")

while True:
  task = input("Add task: ").strip()
  if task.lower()== 'stop':
    break
  todos.append(task)
print("\n Your todo list: ")
for t in todos:
  print("-", t)