number_of_items_bought = int(input())
price = 5
total_before_tax = price * number_of_items_bought
tax = total_before_tax * 7/100
total = total_before_tax + tax
if number_of_items_bought > 1:
    total = total - (total * 10/100)
print(f"{total:.2f}")