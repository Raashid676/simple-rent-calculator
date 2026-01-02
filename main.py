from datetime import datetime

print(" Simple Rent Calculator")

rent = float(input("Enter your hostel/flat rent: "))
food = float(input("Enter your food expense: "))
electricity_units = float(input("Enter your electricity units used: "))
charge_per_unit = float(input("Enter charge per unit of electricity: "))
persons = int(input("Enter number of persons living in room/flat: "))

total_electricity_bill = electricity_units * charge_per_unit
total_amount = rent + food + total_electricity_bill
per_person = total_amount / persons

print("\n--- Rent Summary ---")
print(f"Total Amount: ₹ {total_amount:.2f}")
print(f"Each person will pay: ₹ {per_person:.2f}")


with open("rent_history.txt", "a") as file:
    file.write(f"{datetime.now()} | Total: ₹ {total_amount:.2f} | Per Person: ₹ {per_person:.2f}\n")
