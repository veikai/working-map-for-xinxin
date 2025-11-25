import json
from flask import Flask, render_template, jsonify

from .db import db
from .models import Point


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


with app.app_context():
    db.create_all()

@app.get("/")
def index():
    return render_template("index.html")


@app.route('/api/shops')
def list_shops():
    with open("data.json") as rf:
        data = json.load(rf)
    print(data)
    return jsonify(data)