![Interface du jeu Puissance 4](assets/capture-jeu.PNG)

# P4++ — Puissance 4 avec intelligence artificielle

P4++ est une application de Puissance 4 développée en Python avec une interface graphique Tkinter. Le joueur humain affronte une intelligence artificielle qui choisit ses coups à l’aide de l’algorithme MinMax avec élagage alpha-bêta.

## Fonctionnalités

- Interface graphique réalisée avec Tkinter.
- Partie joueur contre ordinateur.
- Choix des dimensions du plateau : de 4 à 10 lignes et de 4 à 10 colonnes.
- Choix du nombre de pions à aligner pour gagner (au minimum 3).
- Choix du premier joueur : humain ou ordinateur.
- Trois niveaux de difficulté de l’IA, associés aux profondeurs de recherche 1, 3 et 5.
- Détection des alignements horizontaux, verticaux et diagonaux.
- Annulation et rétablissement des coups (Undo/Redo).

## Technologies

- **Python 3**
- **Tkinter** pour l’interface graphique
- Bibliothèque standard Python (`math`, `random`, `typing`)

Aucune dépendance Python externe n’est utilisée par les fichiers du projet. Tkinter doit toutefois être disponible dans l’installation de Python.

## Organisation des fichiers

| Fichier | Rôle |
|---|---|
| `main_application-project.py` | Point d’entrée et coordination entre l’interface, le modèle et l’IA |
| `vue.py` | Construction des écrans et affichage du plateau avec Tkinter |
| `modele.py` | État du jeu, coups, règles, victoire, annulation et rétablissement |
| `ia.py` | Évaluation des positions et recherche MinMax avec élagage alpha-bêta |
| `constantes.py` | Paramètres par défaut, niveaux de difficulté, identifiants et couleurs |

## Prérequis

- Python 3 installé.
- Tkinter disponible.

Sous Windows, Tkinter est généralement inclus avec l’installation standard de Python. Pour vérifier que Python est accessible, ouvrir un terminal et exécuter :

```bash
python --version
```

## Lancer l’application

1. Télécharger ou cloner le dépôt.
2. Ouvrir un terminal dans le dossier du projet.
3. Lancer la commande :

```bash
python main_application-project.py
```

Si la commande `python` n’est pas reconnue sous Windows, essayer :

```bash
py main_application-project.py
```

## Fonctionnement de l’intelligence artificielle

L’IA utilise MinMax pour explorer les coups possibles en alternant les tours de l’ordinateur et du joueur humain. L’élagage alpha-bêta permet d’interrompre l’exploration de branches qui ne peuvent pas améliorer le résultat recherché.

L’évaluation des positions prend notamment en compte le contrôle de la colonne centrale et des fenêtres horizontales. Les niveaux de difficulté déterminent la profondeur de recherche :

- **Facile** : profondeur 1
- **Moyen** : profondeur 3
- **Difficile** : profondeur 5

## Auteurs

- **Mamadou LY**
- **Kadidiatou DEMBELE**

