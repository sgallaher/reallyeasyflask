import os
from flask import Flask, render_template, request, session, flash, redirect, url_for

app = Flask(__name__)

app.secret_key = os.environ["SECRET_KEY"]

def beClever():
    a = 6
    b = 7
    username = session.get("username")
    if username:
        return username + " said  " + str(a + b)
    return str(a + b)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        session["username"] = request.form["name"]
    return render_template("index.html", text=beClever())
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("home"))


    