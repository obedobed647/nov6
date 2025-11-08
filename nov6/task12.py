word=input("enter:")
vowels="aeiouAEIOU"
count=0
for ch in word:
    if ch in vowels:
        count+=1
        print("no of vowels:",count)
