from flask import Blueprint, render_template, redirect, url_for, session
from models.concert import Concert
from models.user import User
from models import db
from forms.concert_form import ConcertForm
from forms.login_form import LoginForm
from models.actualite import Actualite
from forms.actualite_form import ActualiteForm

admin_bp = Blueprint("admin", __name__)

def is_logged():
    return session.get("admin") == True

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()

        if user and user.password == form.password.data:
            session["admin"] = True
            return redirect(url_for("admin.dashboard"))

    return render_template("admin/login.html", form=form)

@admin_bp.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("admin.login"))

@admin_bp.route("/")
def dashboard():
    if not is_logged():
        return redirect(url_for("admin.login"))

    concerts = Concert.query.all()
    return render_template("admin/dashboard.html", concerts=concerts)

@admin_bp.route("/concert/ajouter", methods=["GET", "POST"])
def ajouter_concert():
    if not is_logged():
        return redirect(url_for("admin.login"))

    form = ConcertForm()

    if form.validate_on_submit():
        concert = Concert(
            titre=form.titre.data,
            description=form.description.data,
            lieu=form.lieu.data,
            date_concert=form.date_concert.data,
            places_total=form.places_total.data,
            places_restantes=form.places_total.data,
            photo=form.photo.data
        )

        db.session.add(concert)
        db.session.commit()

        return redirect(url_for("admin.dashboard"))

    return render_template("admin/concerts.html", form=form)

@admin_bp.route("/concert/modifier/<int:id>", methods=["GET", "POST"])
def modifier_concert(id):
    if not is_logged():
        return redirect(url_for("admin.login"))

    concert = Concert.query.get_or_404(id)
    form = ConcertForm(obj=concert)

    if form.validate_on_submit():
        concert.titre = form.titre.data
        concert.description = form.description.data
        concert.lieu = form.lieu.data
        concert.date_concert = form.date_concert.data
        concert.places_total = form.places_total.data
        concert.places_restantes = form.places_total.data
        concert.photo = form.photo.data

        db.session.commit()

        return redirect(url_for("admin.dashboard"))

    return render_template("admin/concerts.html", form=form)

@admin_bp.route("/concert/supprimer/<int:id>")
def supprimer_concert(id):
    if not is_logged():
        return redirect(url_for("admin.login"))

    concert = Concert.query.get_or_404(id)

    for reservation in concert.reservations:
        db.session.delete(reservation)

    for commentaire in concert.commentaires:
        db.session.delete(commentaire)

    db.session.delete(concert)
    db.session.commit()

    return redirect(url_for("admin.dashboard"))

@admin_bp.route("/actualite/ajouter", methods=["GET", "POST"])
def ajouter_actualite():
    if not is_logged():
        return redirect(url_for("admin.login"))

    form = ActualiteForm()

    if form.validate_on_submit():
        act = Actualite(
            titre=form.titre.data,
            contenu=form.contenu.data,
            date_publication=form.date_publication.data,
            image=form.image.data
        )

        db.session.add(act)
        db.session.commit()

        return redirect(url_for("admin.dashboard"))

    return render_template("admin/actualites.html", form=form)