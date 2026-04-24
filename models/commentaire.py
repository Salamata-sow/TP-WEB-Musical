from models import db

class Commentaire(db.Model):
    __tablename__ = "commentaires"

    id = db.Column(db.Integer, primary_key=True)
    contenu = db.Column(db.Text, nullable=False)

    concert_id = db.Column(db.Integer, db.ForeignKey("concerts.id"))