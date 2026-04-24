from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class ConcertForm(FlaskForm):
    titre = StringField("Titre", validators=[DataRequired()])
    description = TextAreaField("Description", validators=[DataRequired()])
    lieu = StringField("Lieu", validators=[DataRequired()])
    date_concert = DateField("Date du concert", validators=[DataRequired()])
    places_total = IntegerField("Places totales", validators=[DataRequired(), NumberRange(min=1)])
    photo = TextAreaField("Image")
    submit = SubmitField("Enregistrer")