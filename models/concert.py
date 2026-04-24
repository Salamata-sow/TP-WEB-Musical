from models import db

class Concert(db.Model):
    __tablename__ = "concerts"

    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    lieu = db.Column(db.String(150), nullable=False)
    date_concert = db.Column(db.Date, nullable=False)

    places_total = db.Column(db.Integer, nullable=False)
    places_restantes = db.Column(db.Integer, nullable=False)

    photo = db.Column(db.Text)

    commentaires = db.relationship("Commentaire", backref="concert", lazy=True)