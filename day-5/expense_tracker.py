Expenses={   
}
def add_expence():
    item=input("enter the item you spend the money on :")
    amount=int(input("enter the amound you spend on it :"))

    Expenses[item]=Expenses.get(item,0)+amount
    

def view_expences():
    if not Expenses:
        print("Add at least one expence to view them")
        return
    else:
        for item in Expenses.items():
            print(f"for the item {item[0]} you spend :{item[1]} ")
        
def Total_expenses():
    if not Expenses:
            print("Add at least one expence to view them")
            return
    else:
        expenses=Expenses.values()
        Total_expenses=0
        for j in expenses:
            Total_expenses+=j
        print("your total Expenses for today is :",Total_expenses)
    
    
    
while True:
    print("Options\n1.Enter new expence\n" \
    "2.View Expenses\n" \
    "3.Today's total expences\n4.End day\n" \
    "Enter in only numbers")
    Option=int(input())
    if Option==1:
        add_expence()
    elif Option==2:
        view_expences()
    elif Option==3:
        Total_expenses()
    elif Option==4:
        view_expences()
        Total_expenses()
        break
    else:
        print("enter valid options")


