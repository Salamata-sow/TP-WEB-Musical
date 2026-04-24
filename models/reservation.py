from models import db
from datetime import datetime

class Reservation(db.Model):
    __tablename__ = "reservations"

    id = db.Column(db.Integer, primary_key=True)
    concert_id = db.Column(db.Integer, db.ForeignKey("concerts.id"), nullable=False)
    nb_places = db.Column(db.Integer, nullable=False)
    date_reservation = db.Column(db.DateTime, default=datetime.utcnow)

    concert = db.relationship("Concert", backref="reservations")