Date = input("Enter date in MM/DD/YYYY : ").strip()
months = ["January","February","March","April","May","Jun","July","August","September","October","November","December"]

month_str,date_str,year = Date.split("/")
month = int(month_str)
date = int(date_str)
year = int(year)

if 1<=month<=12 and 1<=date<=31 and year>0:
    month_name = months[month-1]
    print(f"{month_name} {date}, {year}")
else:
    print("invalid format, month must be 1-12 and date must be 1-31.")


