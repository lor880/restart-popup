import os

line = "Restart required: we changed one icon, but we will hold your work hostage until you reboot."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
