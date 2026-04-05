from flask import Blueprint

main_bp = Blueprint("templates", __name__, template_folder="templates")

from . import routes  # noqa: E402, F401
