from flask import Blueprint, render_template
from models.concert import Concert
from datetime import date

# ✅ création du blueprint
main_bp = Blueprint("main", __name__)

# 🎵 Concerts à venir
@main_bp.route("/")
def accueil():
    concerts = Concert.query.filter(Concert.date_concert >= date.today()).all()
    return render_template("accueil.html", concerts=concerts, titre="Concerts à venir")

# 🎵 Concerts passés
@main_bp.route("/concerts/passes")
def concerts_passes():
    concerts = Concert.query.filter(Concert.date_concert < date.today()).all()
    return render_template("accueil.html", concerts=concerts, titre="Concerts passés")