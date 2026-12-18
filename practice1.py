Temperature = input("Enter temperature : ").strip().lower()

digits = ""
letter = ""

for char in Temperature:
    if char.isalpha():
        letter = char
    else:
        digits +=char

digits = float(digits)

if letter == 'c':
    Converted_temp = (digits*1.8) + 32
    print(f"Temperature is : {Converted_temp: .1f}F ")
    
elif letter == 'f':
    Converted_temp = (digits-32)*5/9 
    print(f"Temperature is : {Converted_temp: .1f}C ")
else:
    print("Invalid type of Temperature...")
    


