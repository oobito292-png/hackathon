from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# MongoDB connection
client = MongoClient("mongodb+srv://Abith:aizen12@cluster.af5mgue.mongodb.net/")
db = client["food_share"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/expiry", methods=["GET", "POST"])
def expiry():
    if request.method == "POST":
        name = request.form["name"]
        expiry_date = request.form["expiry_date"]
        db.expiry.insert_one({
            "name": name,
            "expiry_date": expiry_date,
            "created_at": datetime.now()
        })
        return redirect(url_for("expiry"))

    items = list(db.expiry.find())
    return render_template("expiry.html", items=items)

@app.route("/leftovers", methods=["GET", "POST"])
def leftovers():
    if request.method == "POST":
        food = request.form["food"]
        quantity = request.form["quantity"]
        storage = request.form["storage"]
        db.leftovers.insert_one({
            "food": food,
            "quantity": quantity,
            "storage": storage,
            "created_at": datetime.now()
        })
        return redirect(url_for("leftovers"))

    leftovers_list = list(db.leftovers.find())
    return render_template("leftovers.html", leftovers=leftovers_list)

@app.route("/sharing", methods=["GET", "POST"])
def sharing():
    if request.method == "POST":
        item = request.form["item"]
        location = request.form["location"]
        db.sharing.insert_one({
            "item": item,
            "location": location,
            "created_at": datetime.now()
        })
        return redirect(url_for("sharing"))

    shares = list(db.sharing.find())
    return render_template("sharing.html", shares=shares)

if __name__ == "__main__":
    app.run(debug=True)
