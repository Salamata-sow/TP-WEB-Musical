from models import db

class Actualite(db.Model):
    __tablename__ = "actualites"

    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(150), nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    date_publication = db.Column(db.Date, nullable=False)

    # 👉 AJOUTE ÇA
    image = db.Column(db.Text)
    genre = db.Column(db.String(100))
    type_actu = db.Column(db.String(100))