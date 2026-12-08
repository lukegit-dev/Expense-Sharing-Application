
from flask import request


def form(res_type, params):

    if request.method != "POST":
        return {
            "status": "error",
            "message": "Expense submission requires POST"
        }, 405

    params = params or {}

    title = params.get("title")
    amount = params.get("amount")
    category = params.get("category")
    expense_date = params.get("expense_date")
    description = params.get("description")

    return {
        "status": "success",
        "message": "Expense details received",
        "expense": {
            "title": title,
            "amount": amount,
            "category": category,
            "expense_date": expense_date,
            "description": description
        }
    }, 200
