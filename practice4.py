
prices = []
while True:
    
    entry = input("Enter item prices or \"checkout\" : ").strip().lower()
    if entry == "checkout":
        break

    try:
        price = float(entry)
    except ValueError:
        print("Enter valid input... numeric value or checkout.")

    if price>0:
        prices.append(price)
    else:
        print("number must be positive...")


subtotal = sum(prices)
item_count = len(prices)
if item_count>=5:
    discount = subtotal*0.15
else:
    discount = 0.0

final_total = subtotal-discount

print("    Summary   ")
print("Total items : ",item_count)
print("Sub-total : ",subtotal)
print("Total discount : ",discount)
print("The total pay-able bill is : " , final_total)
    


    


