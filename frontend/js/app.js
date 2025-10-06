// API FastAPI exposée sur la machine hôte
const API_URL = "http://localhost:8000"; 

// Récupérer les éléments du DOM nécessaires
const form = document.getElementById("form");
const listDiv = document.getElementById("list");
const emptyDiv = document.getElementById("empty");

// Récupérer et afficher la liste des jeux
async function fetchGames() {
  try {

    // Appel à l'API pour obtenir les jeux
    const res = await fetch(`${API_URL}/games`);
    const games = await res.json();

    // Affichage des jeux ou message si la liste est vide
    if (games.length === 0) {
      emptyDiv.style.display = "block";
      listDiv.innerHTML = "";
    } else {
      emptyDiv.style.display = "none";
      listDiv.innerHTML = games.map(g => `
        <div class="game">
          <h3>${g.name}</h3>
          <p>${g.description}</p>
          <p>Âge: ${g.age} | Joueurs: ${g.players} | Durée: ${g.duration} min</p>
          ${g.image ? `<img src="${g.image}" width="150">` : ""}
        </div>
      `).join("");
    }
  } catch (error) {
    console.error("Erreur lors de la récupération des jeux :", error);
  }
}

// Gestion du formulaire
form.addEventListener("submit", async (e) => {
  // Empêcher le rechargement de la page et afficher directement le nouveau jeu
  e.preventDefault();


  // Récupérer les données du formulaire
  const data = {
    name: document.getElementById("name").value.trim(),
    description: document.getElementById("description").value.trim(),
    image: document.getElementById("image").value.trim() || "",
    age: parseInt(document.getElementById("age").value),
    players: document.getElementById("players").value.trim(),
    duration: parseInt(document.getElementById("duration").value),
  };

  // Envoyer les données à l'API, ici notre base de données
  try {
    const res = await fetch(`${API_URL}/games`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(data)
    });

    if (res.ok) { // prend tous les codes 2xx
      let newGame = {};
      try {
        newGame = await res.json(); // récupère le jeu ajouté si disponible
      } catch { /* corps vide */ }


     // Formulaire réinitialisé et mise à jour de l'affichage
      form.reset();
      emptyDiv.style.display = "none";

      // Ajouter directement le nouveau jeu dans la liste
      const gameHtml = `
        <div class="game">
          <h3>${data.name}</h3>
          <p>${data.description}</p>
          <p>Âge: ${data.age} | Joueurs: ${data.players} | Durée: ${data.duration} min</p>
          ${data.image ? `<img src="${data.image}" width="150">` : ""}
        </div>
      `;
      listDiv.innerHTML += gameHtml;

    } else {
      const errText = await res.text();
      alert("Erreur lors de l'ajout du jeu : " + errText);
    }
  } catch (error) {
    console.error("Erreur lors du POST :", error);
    alert("Impossible de contacter l'API.");
  }
});

// Charger la liste au démarrage
fetchGames();
