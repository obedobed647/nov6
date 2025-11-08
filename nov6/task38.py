a=input("enter")
result=" "
for ch in a:
    if not ch.isdigit():
        result+=ch
print("digits removed",result)
