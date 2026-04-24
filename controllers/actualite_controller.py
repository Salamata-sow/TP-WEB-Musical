from flask import Blueprint, render_template
from models.actualite import Actualite

actualite_bp = Blueprint("actualites", __name__)

# 🔥 TOUT
@actualite_bp.route("/actualites")
def toutes():
    actualites = Actualite.query.order_by(Actualite.date_publication.desc()).all()
    return render_template("actualites/liste.html", actualites=actualites, titre="Toutes les actualités")

# 🔥 PAR GENRE
@actualite_bp.route("/actualites/<genre>")
def par_genre(genre):
    actualites = Actualite.query.filter_by(genre=genre).order_by(Actualite.date_publication.desc()).all()
    return render_template("actualites/liste.html", actualites=actualites, titre=f"{genre.capitalize()}")