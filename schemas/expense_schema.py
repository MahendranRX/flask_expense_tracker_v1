from marshmallow import Schema, fields


class ExpenseSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    amount = fields.Float(required=True)
    category = fields.Str(required=True)
    description = fields.Str(allow_none=True)
    expense_date = fields.Date(required=False)

    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
