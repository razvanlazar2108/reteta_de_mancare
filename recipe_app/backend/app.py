from flask import Flask, request, jsonify 
from flask_cors import CORS # ESENȚIAL pentru a permite Frontend-ului să comunice
from config import Config 
from models import db, Recipe # Importăm obiectul db și modelul Recipe

# --- Functie Factory pentru Inițializare (Best Practice) ---
def create_app():
    # 1. Creăm instanța aplicației Flask
    app = Flask(__name__)
    
    # 2. Configurăm aplicația din clasa Config
    app.config.from_object(Config)

    # 3. Inițializăm baza de date (aici se leagă db de instanța Flask)
    db.init_app(app)
    
    # 4. Configurăm CORS pentru a permite cereri din browser (Frontend)
    # Acesta permite tuturor originilor (adica Frontend-ului tau) sa faca request-uri
    CORS(app) 

    # 5. Crearea tabelelor bazei de date
    # Blocul app.app_context() asigură că operatiunea se face în contextul aplicației Flask
    with app.app_context():
        # Creează tabelele (ca Recipe) în baza de date ('app.db'), dacă nu există
        db.create_all() 

    return app

# Inițializăm aplicația
app = create_app()


# --- Definirea Rutelor RESTful API ---

# 1. GET ALL Recipes (Preluarea tuturor rețetelor)
@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    # Query-ul la baza de date
    recipes = Recipe.query.all() 
    
    # Conversia listei de obiecte Recipe în listă de dicționare/JSON (folosind to_dict din models.py)
    recipes_json = [recipe.to_dict() for recipe in recipes]
    
    # Returnăm răspunsul JSON cu codul de status 200 OK
    return jsonify(recipes_json), 200 

# 2. POST Recipe (Adăugarea unei rețete noi)
@app.route('/api/recipes', methods=['POST'])
def add_recipe():
    # Verifică dacă cererea conține date JSON valide
    if not request.is_json:
        return jsonify({"message": "Cerere invalidă: Datele trebuie să fie JSON."}), 400

    # Preluăm datele JSON trimise de frontend
    data = request.get_json()

    # Validare simplă (se poate extinde mult)
    if not data.get('title') or not data.get('ingredients') or not data.get('instructions'):
        return jsonify({"message": "Lipsesc câmpuri obligatorii (title, ingredients, instructions)."}), 400

    # Creăm un nou obiect Recipe
    new_recipe = Recipe(
        title=data.get('title'),
        ingredients=data.get('ingredients'),
        instructions=data.get('instructions'),
        # Folosim .get() pentru a evita erorile dacă prep_time_minutes lipsește
        prep_time_minutes=data.get('prep_time_minutes')
    )

    try:
        # Salvăm în baza de date
        db.session.add(new_recipe)
        db.session.commit()
        
        # Returnăm rețeta nou creată cu codul de status 201 Created
        return jsonify(new_recipe.to_dict()), 201
    except Exception as e:
        # Prindem excepții (ex: titlul nu este unic, așa cum e definit în models.py)
        db.session.rollback() # Anulăm tranzacția
        return jsonify({"message": f"Eroare la salvare: {str(e)}"}), 500

# 3. PUT Recipe (Actualizarea unei rețete existente)
# Ruta include ID-ul rețetei ca parametru dinamic
@app.route('/api/recipes/<int:id>', methods=['PUT'])
def update_recipe(id):
    # Caută rețeta după ID. Dacă nu o găsește, returnează 404 Not Found.
    recipe = Recipe.query.get_or_404(id)
    
    # Preluăm datele JSON trimise de frontend
    data = request.get_json()

    # Actualizăm câmpurile rețetei cu noile date
    # Folosim .get() cu un fallback (valoarea actuală) pentru a permite actualizări parțiale
    recipe.title = data.get('title', recipe.title)
    recipe.ingredients = data.get('ingredients', recipe.ingredients)
    recipe.instructions = data.get('instructions', recipe.instructions)
    
    # Asigurăm conversia la Integer pentru prep_time_minutes
    prep_time = data.get('prep_time_minutes')
    if prep_time is not None:
        try:
            recipe.prep_time_minutes = int(prep_time)
        except ValueError:
            return jsonify({"message": "Timpul de preparare trebuie să fie un număr întreg."}), 400

    try:
        # Salvăm modificările în baza de date
        db.session.commit()
        
        # Returnăm rețeta actualizată cu codul de status 200 OK
        return jsonify(recipe.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        # Pot apărea erori (ex: noul 'title' nu e unic)
        return jsonify({"message": f"Eroare la actualizare: {str(e)}"}), 500


# 4. DELETE Recipe (Ștergerea unei rețete)
@app.route('/api/recipes/<int:id>', methods=['DELETE'])
def delete_recipe(id):
    # Caută rețeta după ID.
    recipe = Recipe.query.get_or_404(id)
    
    try:
        # Ștergem rețeta din baza de date
        db.session.delete(recipe)
        db.session.commit()
        
        # Returnăm un răspuns gol cu codul de status 204 No Content
        return '', 204
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": f"Eroare la ștergere: {str(e)}"}), 500

# --- Rulare Aplicație ---
if __name__ == '__main__':
    # Rulează aplicația pe localhost:5000 cu modul de debug activat
    app.run(debug=True)