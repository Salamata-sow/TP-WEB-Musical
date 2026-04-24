from flask import Blueprint, render_template, redirect, url_for, flash
from models.concert import Concert
from models.commentaire import Commentaire
from models.reservation import Reservation
from models import db
from forms.commentaire_form import CommentaireForm
from forms.reservation_form import ReservationForm

concert_bp = Blueprint("concerts", __name__)

@concert_bp.route("/<int:id>", methods=["GET", "POST"])
def detail(id):
    # Récupérer le concert
    concert = Concert.query.get_or_404(id)

    # Image dynamique
    image = concert.photo if concert.photo else "https://images.unsplash.com/photo-1501386761578-eac5c94b800a"

    # Formulaires
    commentaire_form = CommentaireForm()
    reservation_form = ReservationForm()

    # ========================
    # 💬 COMMENTAIRE
    # ========================
    if commentaire_form.submit.data and commentaire_form.validate_on_submit():
        commentaire = Commentaire(
            contenu=commentaire_form.contenu.data,
            concert_id=concert.id
        )
        db.session.add(commentaire)
        db.session.commit()
        return redirect(url_for("concerts.detail", id=id))

    # ========================
    # 🎟️ RÉSERVATION
    # ========================
    if reservation_form.submit.data and reservation_form.validate_on_submit():
        nb_places = reservation_form.nb_places.data

        if nb_places > concert.places_restantes:
            flash("Pas assez de places disponibles", "danger")
        else:
            reservation = Reservation(
                concert_id=concert.id,
                nb_places=nb_places
            )

            concert.places_restantes -= nb_places

            db.session.add(reservation)
            db.session.commit()

            flash("Réservation réussie", "success")

        return redirect(url_for("concerts.detail", id=id))

    return render_template(
        "concerts/detail.html",
        concert=concert,
        image=image,
        commentaire_form=commentaire_form,
        reservation_form=reservation_form
    )