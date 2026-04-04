import secrets

from flask import Flask

from extensions import db, login_manager, migrate
from models import User


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SECRET_KEY"] = secrets.token_hex(32)
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id: str) -> User:
        return db.session.get(User, int(user_id))

    @app.route("/")
    def hello_world():
        return "Hello World!"

    @app.shell_context_processor
    def make_shell_context():
        return dict(db=db, User=User)

    return app
