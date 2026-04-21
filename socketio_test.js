const io = require("socket.io-client");

// Remplacez cette URL par l'URL de votre serveur Rasa exposée via ngrok
const socket = io("https://5fb5-102-244-195-150.ngrok-free.app");

socket.on("connect", () => {
    console.log("Connecté au serveur avec succès !");
    // Vous pouvez personnaliser ce payload selon votre configuration initiale de Rasa
    socket.emit("user_uttered", { message: "Bonjour", customData: { language: "en" } });
});

socket.on("bot_uttered", (data) => {
    console.log("Réponse du bot :", data);
});

socket.on("disconnect", () => {
    console.log("Déconnecté du serveur.");
});

socket.on("connect_error", (err) => {
    console.error("Erreur de connexion :", err);
});