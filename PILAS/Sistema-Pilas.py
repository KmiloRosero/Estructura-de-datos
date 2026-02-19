class Stack:

    def __init__(self):
        self.items = []
        self.size = 0

    def is_empty(self):
        if len(self.items) == 0:
            return True
        else:
            return False

    def push(self, item):
        if item is None:
            print("  [ERROR] Cannot insert a null value into the stack.")
            return
        self.items.append(item)
        self.size += 1
        print(f"  [PUSH] Element inserted at the top of the stack. Current size: {self.size}")

    def pop(self):
        if not self.is_empty():
            removed_item = self.items.pop()
            self.size -= 1
            print(f"  [POP] Element removed from the top of the stack. Remaining elements: {self.size}")
            return removed_item
        else:
            print("  [WARNING] Cannot perform pop. The stack is empty.")
            return None

    def top(self):
        if not self.is_empty():
            top_element = self.items[-1]
            print(f"  [TOP] Top element of the stack: {top_element}")
            return top_element
        else:
            print("  [WARNING] Cannot retrieve top. The stack is empty.")
            return None

    def display_stack(self):
        if self.is_empty():
            print("  [INFO] The stack is currently empty.")
        else:
            print(f"  [STACK] Contents (bottom → top): {[str(item) for item in self.items]}")

    def get_size(self):
        total = len(self.items)
        print(f"  [SIZE] The stack contains {total} element(s).")
        return total


class Transaction:

    def __init__(self, transaction_type, amount):
        self.transaction_type = transaction_type
        self.amount = amount

    def __str__(self):
        action = "Deposit" if self.transaction_type == "deposit" else "Withdrawal"
        return f"{action} of ${self.amount:,.2f}"


class BankAccount:

    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance
        self.history = Stack()

    def deposit(self, amount):
        if amount <= 0:
            print("  [ERROR] Deposit amount must be greater than zero.")
            return
        self.balance += amount
        transaction = Transaction("deposit", amount)
        self.history.push(transaction)
        print(f"  [OK] {transaction} completed. Current balance: ${self.balance:,.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("  [ERROR] Withdrawal amount must be greater than zero.")
            return
        if amount > self.balance:
            print(f"  [ERROR] Insufficient funds. Available balance: ${self.balance:,.2f}")
            return
        self.balance -= amount
        transaction = Transaction("withdrawal", amount)
        self.history.push(transaction)
        print(f"  [OK] {transaction} completed. Current balance: ${self.balance:,.2f}")

    def undo_last_transaction(self):
        last = self.history.pop()
        if last is None:
            print("  [INFO] No transactions available to undo.")
            return
        if last.transaction_type == "deposit":
            self.balance -= last.amount
            print(f"  [UNDO] Reversed: {last}. Current balance: ${self.balance:,.2f}")
        elif last.transaction_type == "withdrawal":
            self.balance += last.amount
            print(f"  [UNDO] Reversed: {last}. Current balance: ${self.balance:,.2f}")

    def view_last_transaction(self):
        last = self.history.top()
        if last:
            print(f"  [TOP] Last registered transaction: {last}")
        else:
            print("  [INFO] No transactions registered yet.")

    def show_history(self):
        print(f"\n  Full transaction history:")
        self.history.display_stack()
        self.history.get_size()

    def show_account_status(self):
        print(f"\n  {'='*50}")
        print(f"  Account holder : {self.account_holder}")
        print(f"  Available balance : ${self.balance:,.2f}")
        print(f"  Transactions in stack : {self.history.size}")
        print(f"  {'='*50}")


print("\n" + "="*55)
print("   BANKING SYSTEM - TRANSACTION HISTORY WITH STACKS")
print("="*55)

account = BankAccount(account_holder="Carlos Andrade", initial_balance=1000000)
account.show_account_status()

print("\n--- Performing transactions ---")
account.deposit(500000)
account.deposit(250000)
account.withdraw(100000)
account.withdraw(75000)
account.deposit(300000)

account.show_history()
account.view_last_transaction()
account.show_account_status()

print("\n--- Undoing transactions (LIFO) ---")
account.undo_last_transaction()
account.undo_last_transaction()
account.undo_last_transaction()

account.show_history()
account.show_account_status()

print("\n--- Emptying the stack completely ---")
account.undo_last_transaction()
account.undo_last_transaction()
account.undo_last_transaction()

print("\n--- Attempting withdrawal with insufficient funds ---")
account.withdraw(9999999)

print("\n" + "="*55)
print("   END OF SIMULATION")
print("="*55 + "\n")
