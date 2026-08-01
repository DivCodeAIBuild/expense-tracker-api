# Smart Expense Tracker API

## Overview

This project is a REST API built using FastAPI for managing personal expenses. The API supports creating, viewing, updating, deleting, filtering, and calculating expense summaries. Data is stored in a local JSON file, so no database setup is required.

## Features

- Add a new expense
- View all expenses
- Update an existing expense
- Delete an expense
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses for a specific category
- Interactive Swagger documentation

## Tech Stack

- Python 3
- FastAPI
- Pydantic
- Uvicorn
- JSON File Storage
- Pytest

## Project Structure

```text
expense-tracker-api/
│
├── src/
├── tests/
├── README.md
├── AI_NOTES.md
├── requirements.txt
└── .gitignore
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it (Windows):

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
pytest
```

All tests should pass successfully.

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| POST | /expenses | Add Expense |
| GET | /expenses | Get All Expenses |
| PUT | /expenses/{expense_id} | Update Expense |
| DELETE | /expenses/{expense_id} | Delete Expense |
| GET | /expenses/filter | Filter by Category |
| GET | /expenses/total | Overall Total |
| GET | /expenses/total/category | Category Total |