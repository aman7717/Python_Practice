age = int(input("Enter your age: "))
monthly_income = float(input("Enter your monthly income (in ₹): "))
credit_score = int(input("Enter your credit score (300 - 900): "))
has_existing_loan = input("Do you have an existing loan? (yes/no): ").lower()

if age >= 21 and age <= 60:
    if monthly_income >= 25000 and (has_existing_loan == "no" or credit_score >= 750):
        print("\nCongratulations! You are eligible for a loan.")
        
        if credit_score >= 800:
            interest_rate = 8.5
            print("Tier: Platinum Customer")
        elif credit_score >= 700:
            interest_rate = 10.5
            print("Tier: Gold Customer")
        elif credit_score >= 650:
            interest_rate = 12.5
            print("Tier: Silver Customer")
        else:
            interest_rate = 15.0
            print("Tier: Standard Customer")
            
        print(f"Approved Interest Rate: {interest_rate}% per annum")
        
    else:
        print("\nLoan Rejected: Insufficient income or high debt risk.")
else:
    print("\nLoan Rejected: Applicant age must be between 21 and 60.")