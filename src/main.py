from fastapi import FastAPI, Query, HTTPException
from src.models import Expense, ExpenseCreate
from src.storage import load_expenses, save_expenses

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API"
    }


@app.post("/expenses")
def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()

    new_expense = Expense(
        id=len(expenses) + 1,
        **expense.model_dump()
    )

    expenses.append(new_expense.model_dump(mode="json"))

    save_expenses(expenses)

    return new_expense


@app.get("/expenses")
def get_all_expenses():
    return load_expenses()


@app.get("/expenses/filter")
def filter_expenses(category: str = Query(...)):
    expenses = load_expenses()

    filtered = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return filtered

# Get total expenses

@app.get("/expenses/total")
def total_expenses():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return {
        "total_expense": total
    }
    
# Get total expenses by category
    
@app.get("/expenses/total/category")
def total_by_category(category: str = Query(...)):
    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return {
        "category": category,
        "total_expense": total
    }
    
# Delete an expense by ID
    
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)

            save_expenses(expenses)

            return {
                "message": "Expense deleted successfully"
            }

    return {
        "message": "Expense not found"
    }
    
@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: ExpenseCreate):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["title"] = updated_expense.title
            expense["amount"] = updated_expense.amount
            expense["category"] = updated_expense.category.value
            expense["date"] = str(updated_expense.date)

            save_expenses(expenses)
            return expense

    raise HTTPException(status_code=404, detail="Expense not found")