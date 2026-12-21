percentage = input("Enter your percentage : ").strip("%")
nums = int(percentage)

if nums >= 80:
    print("your CGPA is : 4.0")
elif nums >=70:
    print("your CGPA is : 3.7")
elif nums >= 60:
    print("your CGPA is : 3.0")
elif nums >=50:
    print("your CGPA is : 2.0")
else: 
    print("Probation... in this subject.")
