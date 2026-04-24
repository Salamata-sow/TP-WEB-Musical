from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired

class CommentaireForm(FlaskForm):
    # Champ obligatoire
    contenu = TextAreaField("Commentaire", validators=[DataRequired()])

    submit = SubmitField("Envoyer")