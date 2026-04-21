# BACM Bot - Rasa Chatbot Project

Ce projet est un chatbot d'assistance bancaire développé avec le framework open-source **Rasa**. Il est conçu pour assister les clients dans diverses requêtes liées à leurs comptes, transactions, et problèmes techniques.

## Fonctionnalités Principales

- **Salutations et courtoisie** : Le bot peut saluer, répondre aux remerciements et aux demandes de bien-être.
- **Consultation** : 
  - Vérification du solde bancaire.
  - Historique des transactions récentes.
- **Requêtes de services** : Demande de nouveaux chéquiers.
- **Gestion des incidents (Ticketing)** :
  - Déclaration d'un problème (carte bloquée, fraude suspectée, compte piraté, etc.).
  - Extraction automatique des informations du client (nom d'utilisateur, numéro de téléphone).
  - Génération d'un numéro d'incident unique.
  - Suivi de la progression de l'incident via le numéro d'incident.
- **Stockage des données** : Connexion à une base de données PostgreSQL via SQLAlchemy pour stocker les clients et leurs tickets d'incidents de manière persistante.

## Architecture

- **`actions/`** : Contient les actions personnalisées Python (Custom Actions) exécutées par le serveur d'actions Rasa.
  - Sauvegarde des clients et incidents en base de données PostgreSQL (`actions.py`).
  - Suivi des tickets (`actionCheckProgress.py`).
  - Catégorisation des problèmes (`ActionCategorizeIssue.py`).
  - Extraction d'informations (`ActionExtractUsername.py`).
- **`data/`** : Contient les données d'entraînement.
  - `nlu.yml` : Exemples d'intentions et d'entités pour le modèle NLU.
  - `stories.yml` : Scénarios conversationnels (chemins heureux et alternatifs).
  - `rules.yml` : Règles strictes pour la gestion des dialogues (salutations, fallback, collecte de formulaire).
- **`domain.yml`** : Définit l'univers du bot (intentions, entités, slots, réponses, formulaires et actions).
- **`config.yml`** : Configuration du pipeline NLU et des politiques de gestion du dialogue (Core).

## Prérequis

- Python 3.8+
- Rasa (version `3.x`)
- PostgreSQL (pour la base de données des incidents)

## Lancement Local

1. **Entraînement du modèle :**
   ```bash
   rasa train
   ```

2. **Démarrage du serveur d'actions :**
   ```bash
   rasa run actions
   ```

3. **Démarrage du bot en ligne de commande :**
   ```bash
   rasa shell
   ```

## Améliorations Futures (Analyse Critique)

- Refactorisation de l'accès à la base de données pour utiliser un pool de connexions robuste et sécuriser les identifiants hors du code source.
- Amélioration de la gestion de l'état (Slots) au lieu de parcourir manuellement l'historique des événements (Tracker).
- Utilisation optimisée des Formulaires Rasa (Forms) pour collecter avec fluidité et flexibilité les données des clients (Nom, Téléphone, Description) lors d'une déclaration d'incident.
