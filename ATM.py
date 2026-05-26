balance = 10000
transactions = []

def displaybal():
    print(f"your balance is {balance}")

def depositmoney():
    global balance
    amount = int(input("enter amount to deposit:"))

    if amount > 0:
        balance += amount
        transactions.append(f"deposited {amount}")
        print("your amount is deposited")
        
def withdrawmoney():
    global balance
    amount = int(input("enter amount to withdraw:"))

    if amount > 0:
        balance -= amount
        transactions.append(f"withdraw {amount}")
        print("your amount is withdraw")

def show_statement():
    print("\n Transaction Statement:")
    if not transactions:
        print("No transactions yet.")
    else:
        for t in transactions:
            print("-", t)

def atmmenu():
    while True :
        print("\n====== ATM MENU ======")
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Exit")

        choice =input("enter your choice")
        if choice == '1': 
            displaybal()
        elif choice == '2':
            depositmoney()
        elif choice == '3':
            withdrawmoney()
        elif choice == '4':
            show_statement()
        elif choice == '5':
            print("thank you for using atm")
            break
        else :
            print("invalid choice")

atmmenu()