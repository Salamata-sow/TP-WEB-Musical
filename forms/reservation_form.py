from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class ReservationForm(FlaskForm):
    nb_places = IntegerField(
        "Nombre de places",
        validators=[
            DataRequired(),
            NumberRange(min=1, message="Vous devez réserver au moins 1 place.")
        ]
    )

    submit = SubmitField("Réserver")