balance = 5000     
pin = 1234         

while chances > 0:
    entered = int(input("Apna 4-digit PIN daalo: "))
    if entered == pin:
        print("PIN sahi hai. Welcome!")
        break
    else:
        chances = chances - 1
        print("Galat PIN! Chances bache:", chances)

if chances == 0:
    print("Card block ho gaya.")
else:
    while True:
        print("\n----- ATM MENU -----")
        print("1. Balance check")
        print("2. Paise nikalo (Withdraw)")
        print("3. Paise jama karo (Deposit)")
        print("4. Exit")

        choice = int(input("Apna option chuno (1-4): "))

        if choice == 1:
            print("Aapka balance hai: Rs.", balance)

        elif choice == 2:
            amount = int(input("Kitne paise nikalne hain? "))
            if amount > balance:
                print("Balance kam hai!")
            elif amount <= 0:
                print("Galat amount!")
            else:
                balance = balance - amount
                print("Paise nikal gaye. Naya balance: Rs.", balance)

        elif choice == 3:
            amount = int(input("Kitne paise jama karne hain? "))
            if amount <= 0:
                print("Galat amount!")
            else:
                balance = balance + amount
                print("Paise jama ho gaye. Naya balance: Rs.", balance)

        elif choice == 4:
            print("Dhanyavaad! Phir milenge.")
            break

        else:
            print("Galat option! 1 se 4 ke beech chuno.")