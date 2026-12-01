## @package constantes
#  @file constantes.py
#  @brief Définition des constantes globales du jeu (paramètres, couleurs, identifiants).
#  @details Ce module centralise tous les paramètres fixes de l'application.
#  Il sert de référentiel unique pour éviter les "nombres magiques" dans le code
#  et faciliter la modification de l'apparence (thème) ou des règles par défaut.

# PARAMÈTRES PAR DÉFAUT

## @brief Hauteur standard de la grille de jeu (Nombre de lignes).
DEFAUT_LIGNES = 6

## @brief Largeur standard de la grille de jeu (Nombre de colonnes).
DEFAUT_COLS = 7

## @brief Nombre de pions alignés consécutivement nécessaires pour gagner la partie.
DEFAUT_N_GAGNANT = 4

#  NIVEAUX DE DIFFICULTÉ (PROFONDEUR IA)

## @brief Niveau Facile : L'IA ne prévoit que le coup immédiat (Profondeur 1).
NIV_FACILE = 1

## @brief Niveau Moyen : Bon équilibre entre intelligence et rapidité de calcul (Profondeur 3).
NIV_MOYEN = 3

## @brief Niveau Difficile : L'IA anticipe plusieurs tours à l'avance (Profondeur 5) mais devient plus lente.

NIV_DIFFICILE = 5

# IDENTIFIANTS DU MODÈLE 

## @brief Valeur numérique (int) représentant une case libre dans la matrice du plateau.
CASE_VIDE = 0

## @brief Valeur numérique (int) identifiant le joueur humain (Pion Rouge).
JOUEUR_HUMAIN = 1

## @brief Valeur numérique (int) identifiant l'intelligence artificielle (Pion Jaune).
JOUEUR_ORDI = 2

#   DESIGN DE LA GRILLE DE JEU

## @brief Code hexadécimal pour le fond principal de la fenêtre (Bleu nuit).
COULEUR_FOND_FENETRE = "#2c3e50"

## @brief Code hexadécimal pour le corps de la grille (Bleu gris).
COULEUR_PLATEAU = "#34495e"

## @brief Code hexadécimal pour les cercles vides (Gris clair).
COULEUR_VIDE = "#ecf0f1"

## @brief Code hexadécimal pour les pions du joueur Humain (Rouge ).
COULEUR_J1 = "#e74c3c"

## @brief Code hexadécimal pour les pions de l'IA (Jaune ).
COULEUR_J2 = "#f1c40f"

## @brief Couleur du texte général (Blanc).
COULEUR_TEXTE = "#ffffff"

## @brief Couleur de fond des boutons interactifs (Turquoise).
COULEUR_BOUTON = "#1abc9c"

## @brief Couleur du texte à l'intérieur des boutons (Blanc).
COULEUR_BOUTON_TEXTE = "#ffffff"

# DIMENSIONS ET CONSTANTES TECHNIQUES

## @brief Taille en pixels du côté d'une case (carrée) pour le rendu Canvas.
TAILLE_CASE = 70

## @brief Valeur utilisée pour initialiser les scores min/max dans l'algo MinMax.
INFINI = float('inf')