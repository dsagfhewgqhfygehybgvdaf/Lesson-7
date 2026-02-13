print(ord('&'))
print(chr(65))
a=(input("Enter one character."))
if type(a) is str and len(a)==1:
    print("Valid")
else:
    print("Invalid")
ascii= ord(a)
print("The Character is", a)
print("The ASCII value is", ascii)
if ascii >= 65 and ascii <= 90:r
    print("Uppercase Letter")
elif ascii >= 97 and ascii <= 122:
    print("Lowercase Letter")
elif ascii >= 48 and ascii <= 57:
    print("Digit")
elif ascii == 32:
    print("Space")
else:
    print("Symbol")