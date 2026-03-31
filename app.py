from flask import Flask

from extensions import db


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    db.init_app(app)

    @app.route("/")
    def hello_world():
        return "Hello World!"

    return app
