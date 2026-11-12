categories=["Food","Transport","WiFi","Electricity","Shopping","Rent","Impromptu buying"]
def show_menu():
        print("\n CampusHub Expense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Exit")
while True:
     show_menu()
     choice=int(input("Enter your choice (1-3): "))
if choice=="1":
    for i,category in enumerate(categories, start=1):    
         print(f"{i}: {category}")
category_choice=int(input("Select a category (1-7): "))
if 1<=category_choice<=7:
                 amount=float(input("Enter the expense amount: "))
                 print(f"Expense of {amount} added to {categories[category_choice-1]}.")
    
else:
     print("Invalid category choice.")
if choice=="2":
     print("Viewing expenses...")
elif choice=="3":
     print("Exiting the program.Goodbye!")
else:
    print("Invalid choice!")
        #Opens menu