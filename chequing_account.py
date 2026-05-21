"""
Application Programming CCGC 5003   Summer 2026
Project: Simple Chequing Account Application
Date: May 2026
Developed by: IATIDEL AKIK

Description:
This program simulates a simple chequing account (ATM).
The user can deposit, withdraw, check balance, and view transaction history.
The application is divided into functions for clean and readable code.
"""


# ─── Global Variables ───────────────────────────────────────────
account_balance = 0.00
transactions = f"{'Transaction Type':<20} {'Previous Balance':>20} {'Amount':>20} {'Updated Balance':>20}\n"
transactions += "-" * 80 + "\n"


# ─── Functions ──────────────────────────────────────────────────

def author_info():
    """Displays developer name and college."""
    print("Developed by: IATIDEL AKIK".rjust(80))
    print("Humber College — Cloud Computing".rjust(80))


def display_menu():
    """Displays the main menu."""
    print("\n" + "=" * 50)
    print("       Simple Chequing Account — ATM")
    print("=" * 50)
    print("1.  Deposit")
    print("2.  Display Balance")
    print("3.  Withdraw")
    print("4.  Display Transactions")
    print("5.  Exit")
    print("=" * 50)


def deposit(balance, transaction_log):
    """Handles deposit logic."""
    try:
        amount = float(input("Enter deposit amount:\t$"))
        if amount > 0:
            transaction_log += f"{'Deposit':<20} {balance:>20.2f} {amount:>20.2f} {balance + amount:>20.2f}\n"
            balance += amount
            print(f"✅ Deposit successful! New balance: ${balance:.2f}")
        else:
            print("❌ Amount must be greater than zero.")
    except ValueError:
        print("❌ Invalid input. Please enter a number.")
    return balance, transaction_log


def display_balance(balance):
    """Displays current account balance."""
    print(f"\n💰 Current Balance: ${balance:.2f}")


def withdraw(balance, transaction_log):
    """Handles withdrawal logic."""
    try:
        amount = float(input("Enter amount to withdraw:\t$"))
        if amount <= 0:
            print("❌ Amount must be greater than zero.")
        elif amount > balance:
            print("❌ Insufficient funds.")
        else:
            transaction_log += f"{'Withdrawal':<20} {balance:>20.2f} {amount:>20.2f} {balance - amount:>20.2f}\n"
            balance -= amount
            print(f"✅ Withdrawal successful! New balance: ${balance:.2f}")
    except ValueError:
        print("❌ Invalid input. Please enter a number.")
    return balance, transaction_log


def display_transactions(transaction_log):
    """Displays all transactions."""
    print("\n--- Transaction History ---")
    print(transaction_log)


# ─── Main Function ───────────────────────────────────────────────

def main():
    global account_balance, transactions
    author_info()

    print("\nWelcome to the Simple Chequing Account App!")
    try:
        account_balance = float(input("Enter your opening balance:\t$"))
    except ValueError:
        print("Invalid input. Starting balance set to $0.00")
        account_balance = 0.00

    choice = ""
    while choice != "5":
        display_menu()
        choice = input("Enter your choice (1-5):\t")

        if choice == "1":
            account_balance, transactions = deposit(account_balance, transactions)
        elif choice == "2":
            display_balance(account_balance)
        elif choice == "3":
            account_balance, transactions = withdraw(account_balance, transactions)
        elif choice == "4":
            display_transactions(transactions)
        elif choice == "5":
            print("\nThank you for using our ATM. Goodbye! 👋")
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")


main()