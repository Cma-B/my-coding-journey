import os 
print("✨Website monitor, Simple version\n")

sites = []
print("Enter websites one by one and type 'done' to finish.\n")
while True:
  site = input(" Enter a website: ").strip()
  if site.lower() == "done" or site == "":
    break
  sites.append(site)

if not sites:
  print("No websites entered. Exiting.")
  exit()

for site in sites:
  print(f"\n 🔎 Checking {site}")
  print("----------------------------")
  os.system("ping -c 1 "+ site)
  print("----------------------------")
