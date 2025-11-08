s=("hello2026")
result=" "
for char in s:
    if not char.isdigit():
        result+=char
print("without digit:",result)
