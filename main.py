from database import create_table
from expense import add_expense
from analytics import plot_exp
from analytics import all_expenses
from analytics import budget
create_table()
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Budget")
    print("4. Show Graph")
    print("5. Exit")
    choice=input("enter choice:")
    if choice=="1":
        amt=float(input("Amount: "))
        cat=input("Category: ")
        date=input("Date(DD-MM-YYYY): ")
        note=input("Note: ")
    
        add_expense(amt,cat,date,note)
        print("expense added successfully!")

    elif choice=="2":
        data=all_expenses()
        for row in data:
            print(row)

    elif choice=="3":
        l=float(input("Enter your Budget: "))
        budget(l)
    
    elif choice=="4":
        plot_exp()
        
    
    elif choice=="5":
        print("You have exited")
        break
    
    else:
        print("Invalid choice")

