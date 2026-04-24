from flask import Flask
from config import Config
from models import db

from controllers.main_controller import main_bp
from controllers.concert_controller import concert_bp
from controllers.admin_controller import admin_bp

from controllers.actualite_controller import actualite_bp



app = Flask(__name__)
app.config.from_object(Config)


# Initialisation DB
db.init_app(app)

# Routes
app.register_blueprint(main_bp)
app.register_blueprint(actualite_bp)
app.register_blueprint(concert_bp, url_prefix="/concert")
app.register_blueprint(admin_bp, url_prefix="/admin")

if __name__ == "__main__":
    app.run(debug=True)