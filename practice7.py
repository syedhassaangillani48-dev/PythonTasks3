numbers = [1,2,3,4,5]
try:
    k = int(input("Enter a value of k :"))
    if k<0 or k>5:
        print("Value must be between (1-5)...")
    else:
        print(numbers[-k:]+numbers[:-k])
except ValueError:
    print("Enter a valid input...")
except NameError:
    pass
