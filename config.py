class Config:
    # Clé secrète pour Flask-WTF
    SECRET_KEY = "secret"

    # Connexion MariaDB avec l'utilisateur créé pour Flask
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://flaskuser:flaskpass@localhost/musical_actu"

    SQLALCHEMY_TRACK_MODIFICATIONS = False