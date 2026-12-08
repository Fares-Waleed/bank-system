
accounts = {
    "fareswaleed": {"password": "3496", "balance": 2500, "history": []},
    "mazenessam": {"password": "5787", "balance": 7500, "history": []},
    "omarlotf": {"password": "6785", "balance": 8000,  "history": []},
    "momensalama": {"password": "0364", "balance": 4000,  "history": []},
    "shahddahab": {"password": "5943", "balance": 1200, "history": []},
    "janataha": {"password": "5908", "balance": 5000,  "history": []},
    
}

p = ""

print("----->Welcome<-----")

has_account = input("Do you have account : (yes,no) ").strip().lower()

if has_account == "no":

    new_account = input("Please enter a user name: ").strip().lower()

    while not new_account.isalnum():
        new_account = input("Please just use characters and numbers in your user ----> TRY AGAIN: ").strip().lower()

    while new_account in accounts:
        new_account = input("This name is taken -----> TRY AGAIN: ").strip().lower()


    p = input("Please enter 4 numbers for password: ").strip()

    while len(p) != 4 or not p.isdigit():
       p = input("Wrong password ----> TRY AGAIN: ").strip()

    first_balance = float(input("Please enter your first balance: ").strip())

    while first_balance < 0:
        first_balance = float(input("Balance cannot be negative -----> TRY AGAIN: ").strip())

    accounts[new_account] = {
        "password": p,
        "balance": first_balance,
    
        "history": [f"deposit: {first_balance}"]
    }

    username = new_account

    print("----->Successfully Account<-----")

else:

     username = input("Enter your username: ").strip().lower()

     while username not in accounts:
         username = input("User not found please try again: ").strip().lower()

    

     
        
     p = input("Enter your password: ").strip()

     while accounts[username]["password"] != p :
         p = input("Password is wrong try again: ").strip()
            

         if accounts[username]["password"] == p:
            print("Welcome :)")


     x = input("Please choose your bank transaction: Withdrawal - Deposit: ").strip().lower()

     while x != "withdrawal" and x != "deposit":
        x = input("Please choose a bank transaction: ").strip().lower()

     if x == "deposit": 

          fresh_money = float(input("Put your money: ").strip())

          while fresh_money <= 0:
           fresh_money = float(input("Amount must be greater than 0: ").strip())

          accounts[username]["balance"] = accounts[username]["balance"] + fresh_money

          accounts[username]["history"].append(f"deposit: {fresh_money}")

          print("Your balance equals %f" % accounts[username]["balance"])

     else:

              withdrawal_money = float(input("Enter amount to withdraw: ").strip())

              while withdrawal_money <= 0 or withdrawal_money > accounts[username]["balance"]:
               withdrawal_money = float(input("Invalid amount, TRY AGAIN: ").strip())

              accounts[username]["balance"] = accounts[username]["balance"] - withdrawal_money

              accounts[username]["history"].append(f"withdrawal: {withdrawal_money}")

              print("Your balance equals %f" % accounts[username]["balance"])

print("-----> THX for using our bank :) <-----")