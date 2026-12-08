
from flask import request


def form(res_type, params):

    if request.method != "POST":
        return {
            "status": "error",
            "message": "Expense submission requires POST"
        }, 405

    return {
        "status": "success",
        "message": "Expense form endpoint reached"
    }, 200