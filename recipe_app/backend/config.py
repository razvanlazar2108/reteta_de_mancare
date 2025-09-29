import os

# Determinăm directorul de bază al aplicației pentru a asigura calea corectă către baza de date
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Cheie secretă folosită de Flask pentru sesiuni și securitate.
    # O setăm dintr-o variabilă de mediu (preferabil) sau folosim un fallback.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'o-cheie-secreta-foarte-putin-secreta'

    # Configurarea bazei de date SQLAlchemy
    # Specificăm că vom folosi SQLite (sqlite:///) și calea către fișierul bazei de date (os.path.join(basedir, 'app.db'))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
        
    # Dezactivăm notificarea care avertizează despre modificările viitoare în SQLAlchemy,
    # pentru a nu polua consola cu mesaje inutile.
    SQLALCHEMY_TRACK_MODIFICATIONS = False