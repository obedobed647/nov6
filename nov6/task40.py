def extract_numbers(s):
    result=" "
    for ch in s:
        if ch.isdigit():
            result+=ch
    return result
text=input("enter a string:")
print("numbers in the string:",extract_numbers(text))
