from flask import Blueprint, redirect, render_template, request, url_for
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    set_access_cookies,
    unset_jwt_cookies,
)
from werkzeug.security import check_password_hash

auth_bp = Blueprint("auth", __name__)

# Example user store (use a DB in real apps)
USERS = {
    "alice": {
        "password_hash": "$2b$12$..."  # bcrypt hash
    }
}


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = USERS.get(username)
        if not user or not check_password_hash(user["password_hash"], password):
            return render_template("login.html", error="Invalid credentials")

        access_token = create_access_token(identity=username)
        response = redirect(url_for("dashboard"))
        set_access_cookies(response, access_token)
        return response

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    response = redirect(url_for("login"))
    unset_jwt_cookies(response)
    return response
