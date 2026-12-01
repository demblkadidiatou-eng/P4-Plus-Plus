
# P4++ — Puissance 4 avec intelligence artificielle

![Interface du jeu Puissance 4](assets/capture-jeu.PNG)

## Présentation

P4++ est un projet académique réalisé dans le cadre de la mise en pratique des enseignements de Génie logiciel, Interfaces Homme-Machine (IHM) et Algorithmique.

L'objectif était de concevoir et développer une application de Puissance 4 en Python, dotée d'une interface graphique avec Tkinter et d'une intelligence artificielle basée sur l'algorithme Minimax.

Ce projet nous a permis de travailler sur la conception logicielle, la séparation des responsabilités entre les différents modules, la création d'une interface utilisateur et l'implémentation d'un algorithme de recherche de coups.

## Fonctionnalités

- Jeu contre une intelligence artificielle.
- Configuration de la taille du plateau (de 4 à 10 lignes et colonnes).
- Choix du nombre de pions à aligner pour gagner.
- Trois niveaux de difficulté pour l'IA.
- Choix du joueur qui commence.
- Détection des victoires horizontales, verticales et diagonales.
- Gestion des égalités.
- Annulation et rétablissement des coups (Undo/Redo).

## Intelligence artificielle

L'adversaire informatique repose sur l'algorithme **Minimax**, associé à l'élagage **Alpha-Bêta**.

L'algorithme explore les coups possibles en alternant deux phases :
- Maximisation du score pour l'ordinateur.
- Minimisation du score pour anticiper les réponses de l'adversaire.

Une fonction heuristique évalue les positions à partir de plusieurs critères :
- Le contrôle de la colonne centrale.
- Les alignements horizontaux.
- Le nombre de pions et de cases libres dans les fenêtres analysées.
- Les possibilités offensives et les menaces adverses.

Les niveaux de difficulté correspondent à différentes profondeurs de recherche :

| Niveau | Profondeur |
|---|---:|
| Facile | 1 |
| Moyen | 3 |
| Difficile | 5 |

## Architecture du projet

Le code est organisé en cinq modules Python :

| Fichier | Rôle |
|---|---|
| `main_application-project.py` | Point d'entrée et coordination du déroulement du jeu |
| `vue.py` | Création de l'interface graphique avec Tkinter |
| `modele.py` | Gestion du plateau, des règles, des coups et des historiques |
| `ia.py` | Algorithme Minimax et évaluation des positions |
| `constantes.py` | Paramètres du jeu, identifiants des joueurs et couleurs |

Cette séparation permet de distinguer la logique métier, la présentation graphique et la prise de décision de l'IA.

## Technologies utilisées

- **Python** : développement de l'application et logique du jeu.
- **Tkinter** : interface graphique.
- **Minimax** : exploration des possibilités de jeu.
- **Élagage Alpha-Bêta** : réduction du nombre de branches explorées.
- **Git et GitHub** : gestion de versions et hébergement du code.

## Installation et lancement

### Prérequis

- Python 3 installé.
- Tkinter disponible dans l'installation Python.

### Récupérer le projet

```bash
git clone https://github.com/demblkadidiatou-eng/P4-Plus-Plus.git
cd P4-Plus-Plus
```

### Lancer l'application

```bash
python main_application-project.py
```

## Auteurs

**Kadidiatou DEMBELE** et **Mamadou LY**


