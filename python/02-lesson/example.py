desc = "   coffee at Blue Bottle - $4.85   "
clean = desc.strip().lower()
print(clean)
print("Amount:", float(clean.split("$")[-1]))
