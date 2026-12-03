age = 24
experience = 3
degree = True
salary_expectation = 150000

if age >= 18:
    if experience >= 2:
        if degree == True:
            if salary_expectation <= 200000:
                print("Job application accepted!")
            else:
                print("Salary expectation is too high")
        else:
            print("Degree required")
    else:
        print("Not enough experience")
else:
    print("Too young")