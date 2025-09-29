// js/main.js

// URL-ul de bază al API-ului Flask. 
// Asigură-te că serverul Flask rulează pe acest port.
const API_URL = 'http://127.0.0.1:5000/api/recipes'; 

// Referințe DOM
const recipeForm = document.getElementById('recipe-form');
const recipesContainer = document.getElementById('recipes-container');

// --- Funcții Utilitare pentru DOM ---

/**
 * Generează structura HTML pentru un card de rețetă.
 * Aceasta include datele și butoanele de acțiune (Edit/Delete).
 * @param {Object} recipe - Obiectul rețetă primit de la API (JSON).
 */
function createRecipeCard(recipe) {
    const card = document.createElement('div');
    card.className = 'recipe-card';
    card.setAttribute('data-recipe-id', recipe.id); // Stocăm ID-ul pentru operațiile DELETE/PUT

    // Folosim o structură template literal (backticks) pentru HTML curat
    card.innerHTML = `
        <h3>${recipe.title}</h3>
        <p><strong>Timp de preparare:</strong> ${recipe.prep_time_minutes || 'N/A'} minute</p>
        
        <details>
            <summary>Ingrediente</summary>
            <p>${recipe.ingredients}</p>
        </details>
        
        <details>
            <summary>Instrucțiuni</summary>
            <p style="white-space: pre-wrap;">${recipe.instructions}</p>
        </details>

        <div class="action-buttons">
            <button class="delete-btn" data-id="${recipe.id}">Șterge</button>
            </div>
    `;
    return card;
}

/**
 * Afișează rețetele în containerul principal.
 * @param {Array} recipes - Lista de obiecte rețetă.
 */
function displayRecipes(recipes) {
    recipesContainer.innerHTML = ''; 
    if (recipes.length === 0) {
        recipesContainer.innerHTML = '<p>Nu există rețete adăugate încă. Fii primul!</p>';
        return;
    }

    recipes.forEach(recipe => {
        recipesContainer.appendChild(createRecipeCard(recipe));
    });
}

// --- Logica de Comunicare cu API (Fetch API) ---

/**
 * 1. Preluarea rețetelor (GET /api/recipes)
 */
async function fetchRecipes() {
    try {
        recipesContainer.innerHTML = '<p>Se încarcă rețetele...</p>';
        const response = await fetch(API_URL);
        
        if (!response.ok) {
            throw new Error(`Eroare HTTP: ${response.status}`);
        }
        
        const recipes = await response.json();
        displayRecipes(recipes);
    } catch (error) {
        console.error('Eroare la preluarea rețetelor:', error);
        recipesContainer.innerHTML = `<p class="error">A apărut o eroare la conectarea cu serverul Flask. Asigură-te că rulează!</p>`;
    }
}

/**
 * 2. Adăugarea unei rețete noi (POST /api/recipes)
 */
async function addRecipe(event) {
    event.preventDefault(); // Oprim reîncărcarea paginii (comportament implicit form)

    const formData = new FormData(recipeForm);
    const recipeData = {
        title: formData.get('title'),
        ingredients: formData.get('ingredients'),
        instructions: formData.get('instructions'),
        // Asigurăm că e număr, altfel trimitem null dacă e gol
        prep_time_minutes: parseInt(formData.get('prep_time_minutes')) || null 
    };
    
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(recipeData) 
        });

        if (response.status === 201) { 
            // 201 Created - Succes
            const newRecipe = await response.json();
            alert(`Rețeta "${newRecipe.title}" a fost adăugată!`);
            recipeForm.reset(); 
            fetchRecipes(); // Reîmprospătăm lista pentru a o include pe cea nouă
        } else {
            // Dacă serverul returnează o eroare (ex: titlu duplicat)
            const error = await response.json();
            alert(`Eroare la adăugare: ${error.message || 'Verifică datele introduse.'}`);
        }
    } catch (error) {
        console.error('Eroare la trimiterea rețetei:', error);
        alert('Eroare de rețea. Nu s-a putut conecta la server.');
    }
}

/**
 * 3. Ștergerea unei rețete (DELETE /api/recipes/<id>)
 */
async function deleteRecipe(id) {
    if (!confirm('Ești sigur că vrei să ștergi această rețetă?')) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: 'DELETE'
        });

        if (response.status === 204) { 
            // Cazul 1: Ștergere reușită (204 No Content)
            alert('Rețetă ștearsă cu succes!');
            fetchRecipes(); // Reîmprospătăm lista
        } else if (response.status === 404) {
            // Cazul 2: Rețeta nu a fost găsită (din cauza get_or_404 în app.py)
            alert('Eroare: Rețeta nu a fost găsită!');
        } else {
            // Cazul 3: Orice altă eroare (400, 500 etc.)
            // Încercăm să citim răspunsul JSON doar dacă statusul nu este 204
            const error = await response.json(); 
            alert(`Eroare la ștergere: ${error.message || 'A apărut o eroare necunoscută.'}`);
        }
    } catch (error) {
        console.error('Eroare la ștergere:', error);
        alert('Eroare de rețea. Verifică serverul și conexiunea.');
    }
}


// --- Inițializare: Ascultarea evenimentelor ---

// 1. Ascultă evenimentul de 'submit' pe formular
recipeForm.addEventListener('submit', addRecipe);

// 2. Ascultă evenimentele pe containerul de rețete pentru a intercepta clicurile pe butoane
// Folosim event delegation: ascultăm pe containerul părinte pentru butoanele generate dinamic
recipesContainer.addEventListener('click', (event) => {
    // Verificăm dacă elementul pe care s-a dat click este butonul de ștergere
    if (event.target.classList.contains('delete-btn')) {
        const id = event.target.getAttribute('data-id');
        deleteRecipe(id);
    }
    // Aici se poate adăuga logica pentru butonul de editare
});

// 3. Încarcă rețetele la prima încărcare a paginii
document.addEventListener('DOMContentLoaded', fetchRecipes);