print("Enter the date and when to pay the due amount to calculate how many days left to paythe due amount")
from datetime import datetime
date_str = input("Enter the date (YYYY-MM-DD): ")
pay_date_str = input("Enter the pay date (YYYY-MM-DD): ")

try:
    date = datetime.strptime(date_str, "%Y-%m-%d")
    pay_date = datetime.strptime(pay_date_str, "%Y-%m-%d")
    days_left = (pay_date - date).days
    if days_left < 0:
        print("The pay date has already passed.")
    else:
        print(f"You have {days_left} days left to pay the due amount.")
except ValueError:
    print("Invalid date format. Please enter the date in YYYY-MM-DD format.")
    