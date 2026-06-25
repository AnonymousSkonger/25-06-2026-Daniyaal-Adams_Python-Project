# START
# GET the number of employees.
# Create empty lists for: Names, Ages, Salaries, Statuses 
# Use a for loop to read employee details: 
#   GET Full Name
#   GET Age
#   GET Salary
#   GET Status
# Store the values in lists and repeat until end of the number of employees
# Use another for loop to process each employee:
#   If Salary > 10000:
#       Calculate Tax = Salary × 10%
#   Else:
#       Tax = 0
# Calculate Final Salary = Salary − Tax
# Display employee details, tax deducted, and final salary.
# END

#-----CODE-----#

# Lists to store employee information
names = []
ages = []
salaries = []
statuses = []

# Read number of employees
employee_num = int(input("Enter how many employees there are: "))

# Input employee details
for i in range (employee_num):
    name = input("\nEnter employee full name: ")
    age = int(input("Enter employee age: "))
    salary = float(input("Enter employee salary: "))
    status = input("Enter employee status (Active/Not Active): ")

    # Store values in lists
    names.append(name)
    ages.append(age)
    salaries.append(salary)
    statuses.append(status)

# Display employee details
print("Employee Details")
for i in range(employee_num):
    print(f"\nName: {names[i]}")
    print(f"Age: {ages[i]}")
    print(f"Salary: R{salaries[i]}")
    print(f"Status: {statuses[i]}")

    # Calculate tax and VAT salary
    if salaries[i] > 10000:
        tax = salaries[i] * 0.10
    else:
        tax = 0

    final_salary = salaries[i] - tax

    # Display tax deducted and final salary
    print(f"Tax Deducted: R{tax}")
    print(f"Final Salary: R{final_salary}")
