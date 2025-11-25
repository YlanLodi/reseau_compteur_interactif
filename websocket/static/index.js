// Fichier : static/websocket.js
const counterDisplay = document.querySelector('.box');
const socket = new WebSocket(`ws://${window.location.host}/ws`);
console.log(socket)

// Gestion de l'ouverture de la connexion
socket.onopen = function(event) {
    console.log("Connecté au serveur WebSocket");
};

// Fonctions pour envoyer les actions
function add() {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send("add");
    } else {
        console.error("WebSocket non connecté");
    }
}

function sub() {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send("sub");
    } else {
        console.error("WebSocket non connecté");
    }
}

// Réception des mises à jour du compteur
socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    counterDisplay.textContent = data.counterValue;
    console.log("Nouvelle valeur reçue:", data.counterValue);
};

// Gestion des erreurs
socket.onerror = function(error) {
    console.error("Erreur WebSocket:", error);
    counterDisplay.style.color = "red";
};

// Gestion de la fermeture
socket.onclose = function(event) {
    console.log("Connexion WebSocket fermée");
};

// Fonctions pour envoyer les actions
function add() {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send("add");
    } else {
        console.error("WebSocket non connecté");
    }
}

function sub() {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send("sub");
    } else {
        console.error("WebSocket non connecté");
    }
}