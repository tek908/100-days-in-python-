#Make a private bank acc
def create_account(initial_balance):
    balance = initial_balance # private variable
    def deposit(amount):
        nonlocal balance 
        balance += amount 
        return f"Deposited : {amount}, New balance : {balance}"
    def withdraw(amount):
        nonlocal balance
        if amount > balance :
            return "Insufficient funds!"
        balance -= amount
        return f"withdrew :{amount}, New Balance : {balance}"
    def get_balance():
        tax = 1 
        return f"visa balance: {balance/tax}"
        
    return {"deposit": deposit,"withdraw": withdraw,"get_balance":get_balance}
account = create_account(1000)
print(account["deposit"](500))
print(account["withdraw"](200))
print(account["get_balance"]())
