s=input("enter:")
punctuations=(",.)&&%%$#@!")
result=" "
for ch in s:
    if ch not in punctuations:
        result+=ch
print("after removing punctuations:",result)
