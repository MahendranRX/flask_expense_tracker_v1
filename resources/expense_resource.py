from flask import request
from flask_restful import Resource
from database.db import db
from models.expense import Expense
from schemas.expense_schema import ExpenseSchema
from marshmallow import ValidationError

expense_schema = ExpenseSchema()
expenses_schema = ExpenseSchema(many=True)


class ExpenseListResource(Resource):

    def get(self):

        expenses = Expense.query.all()

        return {
            "count": len(expenses),
            "data": [expense.to_dict() for expense in expenses]
        }, 200

    def post(self):
        try:
            data = expense_schema.load(request.get_json())
        except ValidationError as err:
            return {
                "message": "Validation failed",
                "errors": err.messages
            }, 400

        expense = Expense(**data)

        db.session.add(expense)
        db.session.commit()

        return {
            "message": "Expense created successfully",
            "data": expense.to_dict()
        }, 201


class ExpenseResource(Resource):

    def get(self, id):

        expense = Expense.query.get(id)

        if not expense:
            return {
                "message": "Expense not found."
            }, 404

        return {
            "data": expense.to_dict()
        }, 200

    def put(self, id):

        expense = Expense.query.get(id)

        if not expense:
            return {
                "message": "Expense not found"
            }, 404

        try:
            data = expense_schema.load(
                request.get_json(),
                partial=True
            )
        except ValidationError as err:
            return {
                "message": "Validation failed",
                "errors": err.messages
            }, 400

        expense.update(data)

        db.session.commit()

        return {
            "message": "Expense updated successfully",
            "data": expense.to_dict()
        }, 200

    def delete(self, id):

        expense = Expense.query.get(id)

        if not expense:
            return {
                "message": "Expense not found"
            }, 404

        db.session.delete(expense)

        db.session.commit()

        return {
            "message": "Expense deleted successfully"
        }, 200
