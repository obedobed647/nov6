text=input("enter:")
if len(text)>=0:
    result=text[0].upper()+text[1:-1]+text[-1].upper()
    print("converted:",result)
else:
    print("invalid text")
