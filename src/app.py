from flask import Flask, redirect, render_template, url_for
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, jwt_required

from auth import auth_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

jwt = JWTManager(app)
bcrypt = Bcrypt(app)

app.register_blueprint(auth_bp)


@app.route("/")
def index():
    return redirect(url_for("auth.login"))


@app.route("/dashboard")
@jwt_required()
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)
