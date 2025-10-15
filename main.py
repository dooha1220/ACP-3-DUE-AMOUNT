# Function to calculate due amount
def calculate_due_amount(total_bill, amount_paid):
    due = total_bill - amount_paid
    return due

# Taking input from user
total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid by customer: "))

# Calculate due
due_amount = calculate_due_amount(total_bill, amount_paid)

# Display result
print("The customer's due amount is:", due_amount)
