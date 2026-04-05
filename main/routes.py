from flask import render_template

from extensions import db
from main import main_bp
from models import Club


@main_bp.route("/")
def hello_world():
    return "Hello World!"


@main_bp.route("/clubs/<int:club_id>")
def club_page(club_id: int) -> str:
    club = db.get_or_404(Club, club_id)

    return render_template("club/view.html", club=club)
