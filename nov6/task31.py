s=input("enter:")
if s.isalnum()and any (ch.isalpha() for ch in s) and any(ch.isdigit() for ch in s):
    print("contains num,alpha")
else:
    print("contains only one")
