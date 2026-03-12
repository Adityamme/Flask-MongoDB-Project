from flask import Flask, jsonify, render_template, request, redirect, url_for
import json
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb+srv://admin:admin123@cluster0.hodagtj.mongodb.net/?appName=Cluster0")
db = client["flaskdb"]
collection = db["users"]

# API route
@app.route('/api')
def api():
    with open('data.json') as f:
        data = json.load(f)
    return jsonify(data)

# Form page
@app.route('/')
def form():
    return render_template("form.html")

# Form submission
@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form['name']
        email = request.form['email']

        collection.insert_one({
            "name": name,
            "email": email
        })

        return redirect(url_for('success'))

    except Exception as e:
        return f"Error: {str(e)}"

# Success page
@app.route('/success')
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)