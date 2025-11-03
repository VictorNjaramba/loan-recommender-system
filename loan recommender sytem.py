print("=== AI-BASED LOAN RECOMMENDER ===")
name = input("Enter Applicant Name: ")
fuliza_limit = float(input("Enter Fuliza Limit (KES): "))
salary = float(input("Enter Monthly Salary (KES): "))
crb_status = input("Enter CRB Status (Listed/Not Listed): ")
if fuliza_limit < 0 or salary < 0:
    print("Error:Negative values are not allowed.")
    exit()
if crb_status == "Listed":
    loan_category = "Not Eligible"
    max_loan = 0
    remarks = "CRB issues detected"
elif fuliza_limit > 10000 and salary > 50000:
    loan_category = "Platinum Loan"
    max_loan = 1000000
    remarks = "Excellent borrower"
elif 5000 <= fuliza_limit <= 10000 and 30000 <= salary <= 50000:
    loan_category = "Gold Loan"
    max_loan = 500000
    remarks = "Reliable borrower"
elif fuliza_limit < 5000 and salary < 30000:
    loan_category = "Silver Loan"
    max_loan = 100000
    remarks = "Fair borrower"
else:
    loan_category = "Not Eligible"
    max_loan = 0
    remarks = "Does not meet criteria"
print("\n--- Loan Recommendation Result ---")
print("Applicant:", name)
print("Fuliza Limit: KES", fuliza_limit)
print("Salary: KES", salary)
print("CRB Status:", crb_status)
print("Loan Category:", loan_category)
print("Maximum Loan Limit: KES", max_loan)
print("Remarks:", remarks)
print("\n---Second method Loan Recommendation Result ---")
print(f"Applicant: {name}")
print(f"Fuliza Limit: KES {fuliza_limit}")
print(f"Salary: KES {salary}")
print(f"CRB Status: {crb_status}")
print(f"Loan Category: {loan_category}")
print(f"Maximum Loan Limit: KES {max_loan}")
print(f"Remarks: {remarks}")
print("\nThank you for using the AI-Based Loan Recommender!")