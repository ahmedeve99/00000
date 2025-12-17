from flask import Flask, redirect, url_for, render_template, session
from flask_login import LoginManager, login_required
from config import *
from models import db
from auth_facebook import init_oauth

app = Flask(__name__)
app.config.from_object('config')

db.init_app(app)
login_manager = LoginManager(app)
init_oauth(app)

@app.route("/")
def index():
    return render_template("dashboard.html")

@app.route("/login/facebook")
def facebook_login():
    from auth_facebook import oauth
    return oauth.facebook.authorize_redirect(FACEBOOK_REDIRECT_URI)

@app.route("/auth/facebook/callback")
def facebook_callback():
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
