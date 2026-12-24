expenses = {}
while True:
    expense = input("Enter your expense with category or \"done\" : ").strip().lower()
    if expense == "done":
        break

    parts = expense.split()
    if len(parts)!=2:
        continue
    else:
        category,amount = parts
    try:
        amount = float(amount)
        if amount <=0:
            continue
    except ValueError:
        continue
    expenses[category] = expenses.get(category,0.0)+amount

if expenses:
    for category, total in sorted(expenses.items()):
        print(f"{category.title()}: ${total:.2f}")
    top_category = max(expenses, key=expenses.get)
    print(f"\nHighest-spending category: {top_category.title()} (${expenses[top_category]:.2f})")
else:
    print("No expenses recorded.")




