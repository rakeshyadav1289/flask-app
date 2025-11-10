import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flashing messages
load_dotenv()
user = os.getenv("MONGO_USER")
password = quote_plus(os.getenv("MONGO_PASS"))
uri = f"mongodb+srv://{user}:{password}@cluster0.8nx1n55.mongodb.net/?appName=Cluster0"
client = MongoClient(uri)
db = client["mydatabase"]
collection = db["mycollection"]
@app.route('/', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        if not name or not email:
            flash("Both name and email are required.")
            return render_template('form.html')
        try:
            collection.insert_one({"name": name, "email": email})
            return redirect(url_for('success'))
        except Exception as e:
            flash(f"Error submitting data: {str(e)}")
            return render_template('form.html')
    return render_template('form.html')
@app.route('/success')
def success():
    return render_template('success.html')
if __name__ == '__main__':
    app.run(debug=True)