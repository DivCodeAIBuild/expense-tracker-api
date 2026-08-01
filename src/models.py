from pydantic import BaseModel
from datetime import date
from enum import Enum


class Category(str, Enum):
    FOOD = "Food"
    TRAVEL = "Travel"
    SHOPPING = "Shopping"
    ENTERTAINMENT = "Entertainment"
    HEALTH = "Health"
    EDUCATION = "Education"
    BILLS = "Bills"
    OTHER = "Other"


class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: Category
    date: date


class Expense(ExpenseCreate):
    id: int