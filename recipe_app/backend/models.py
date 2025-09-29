from flask_sqlalchemy import SQLAlchemy
# 1. Declarație: Obiectul 'db' este declarat aici.
# Inițializarea (db.init_app(app)) va avea loc în app.py pentru a lega db de instanța Flask.
db = SQLAlchemy() 

class Recipe(db.Model):
    # Numele tabelei în baza de date
    __tablename__ = 'recipes'

    # Coloane (Schema de date)
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), unique=True, nullable=False)
    ingredients = db.Column(db.Text, nullable=False) # Text lung pentru o listă de ingrediente
    instructions = db.Column(db.Text, nullable=False) # Text lung pentru pașii de preparare
    prep_time_minutes = db.Column(db.Integer, nullable=True) 

    # Metodă esențială pentru API: Converteste obiectul Python într-un format JSON
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'ingredients': self.ingredients,
            'instructions': self.instructions,
            'prep_time_minutes': self.prep_time_minutes
        }

    # Metodă pentru debugging (reprezentarea obiectului)
    def __repr__(self):
        return f'<Recipe id={self.id} title={self.title}>'