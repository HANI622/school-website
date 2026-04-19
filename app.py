from flask import Flask, render_template,request,redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="school"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        sql = "INSERT INTO contact (name, email, message) VALUES (%s, %s, %s)"
        values = (name, email, message)

        cursor.execute(sql, values)
        db.commit()

        return redirect("/contact")

    return render_template("contact.html")

@app.route('/academics')
def academics():
    return render_template('academics.html')

@app.route('/facilities')
def facilities():
    return render_template('facilities.html')

if __name__ == '__main__':
     app.run(host="0.0.0.0", port=10000)