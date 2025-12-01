print("✨ Website Collector (type 'done' to finish)\n")
sites = []
while True:
  site = input("Enter a website (or type'done' to finish): ").strip()
  if site.lower() == "done":
    break
  if site == "":
    print("⚠️ Empty input. try again.")
    continue
  sites.append(site)

print("\n You entered these websites:")
for s in sites:
    print("-", s)
