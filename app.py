from flask import Flask
from flask_restful import Api
from config import Config
from database.db import db
from resources.expense_resource import ExpenseListResource, ExpenseResource


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

api = Api(app)


api.add_resource(ExpenseListResource, "/expenses")
api.add_resource(ExpenseResource, "/expenses/<int:id>")

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
