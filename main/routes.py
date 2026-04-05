from flask import render_template

from main import main_bp
from services.club_service import ClubService


@main_bp.route("/")
def hello_world():
    return "Hello World!"


@main_bp.route("/clubs/<int:club_id>")
def club_page(club_id: int) -> str:
    club = ClubService.get(club_id)

    return render_template("club/view.html", club=club)
