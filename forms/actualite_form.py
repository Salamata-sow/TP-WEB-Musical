from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired

class ActualiteForm(FlaskForm):
    titre = StringField("Titre", validators=[DataRequired()])
    contenu = TextAreaField("Contenu", validators=[DataRequired()])
    date_publication = DateField("Date", validators=[DataRequired()])
    image = StringField("Image (URL ou base64)")
    genre = StringField("Genre")
    type_actu = StringField("Type")

    submit = SubmitField("Enregistrer")