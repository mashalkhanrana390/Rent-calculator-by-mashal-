
rent = int(input("Enter your hostel room rent: "))
food = int(input("Enter the amount of food ordered: "))
wi_fi = int(input("Enter the monthly Wi-Fi bill: "))
persons = int(input("Enter the number of persons living in the room: "))

total_bill = rent + food + wi_fi

each_person = total_bill / persons

print("Total Hostel Expense:", total_bill)
print("Each person will pay:", each_person)
