import os 
from datetime import datetime 
print(" Website Monitor - professional version \n")
sites = []
print("Enter websites one by one. Type 'done' when finish.\n")

while True:
 
  site = input("your website: ").strip()
  if site.lower() == "done" or site == "":
    break 
  sites.append(site)
if not sites:
  print("No website entered. Exiting")
  exit()

log_file = "monitor_log.txt"
with open(log_file, "a") as f:
  f.write ("\n=== Run at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%s"+ "===\n"))

for site in sites:
  print(f"\n 🔎 Checking {site} ....")
  print("--------------------------")
  result = os.popen("ping -c 2 " + site).read()

  reachable = True
  low = result.lower()
  if "100% packet loss" in low or "0 packets recieved" in low:
    reachable = False 

  status = "REACHABLE" if reachable else "UNREACHABLE"
  print(f"✔️ status for {site}: {status}")
  print("------------------------------")

  with open (log_file, "a") as f:
    f.write(f"\nSite: {site}\n")
    f.write(f"\nStatus: {status} \n")
    f.write(result)
    f.write("----------------------------\n")

print(f"\n All done! Full results saved in {log_file}")
