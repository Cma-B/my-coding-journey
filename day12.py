import os
print("Multiple website checker\n")

sites = [
  "google.com",
  "apple.com",
  "svt.se"
] 
for site in sites:
  print(f"🔎 Checking  {site} .....")
  print("------------------------")
  os.system("ping -c 1 " + site)
  print(f" ✔️ Finished checking {site} \n")
  print("------------------------")
