## @package modele
#  @brief Contient la logique du jeu.
#  @details Il gère la structure de données (l'état du jeu), les règles (gravité, victoire),
#  et la manipulation de l'historique pour les fonctionnalités Undo/Redo.
#  Il est totalement indépendant de l'interface graphique (module "vue").

from typing import List, Dict, Tuple # Import des types pour la signature des fonctions
import constantes as c # Import des constantes globales avec l'alias 'c'

def initialiser_jeu(lignes: int, cols: int, n_align: int, niv_ia: int, commence: int) -> Dict:
    """!
    @brief Crée et retourne la structure de données initiale d'une partie.
    
    @param lignes (int) Hauteur de la grille.
    @param cols (int) Largeur de la grille.
    @param n_align (int) Nombre de pions pour gagner.
    @param niv_ia (int) Difficulté de l'IA.
    @param commence (int) ID du joueur qui débute.
    
    @return (Dict) Le dictionnaire représentant l'état complet du jeu.
    
    @pre lignes >= 4, cols >= 4, n_align >= 3.
    @post Le plateau est vide, l'historique est vide, aucun gagnant défini.
    """
    # Crée une liste de listes (c'est a dire matrice) remplie de 0 avec les dimensions données
    plateau = [[c.CASE_VIDE for _ in range(cols)] for _ in range(lignes)]
    
    # Retourne le dictionnaire contenant tout l'état de la partie
    return {
        "plateau": plateau,         # La grille de jeu
        "lignes": lignes,           # Nombre de lignes
        "cols": cols,               # Nombre de colonnes
        "n_victoire": n_align,      # Objectif d'alignement
        "niveau_ia": niv_ia,        # Niveau de difficulté
        "joueur_courant": commence, # Qui joue maintenant
        "gagnant": None,            # Pas de gagnant au début
        "match_nul": False,         # Pas de match nul au début
        "jeu_termine": False,       # Partie en cours
        "historique": [],           # Pile vide pour le Undo
        "historique_redo": []       # Pile vide pour le Redo
    }

def est_colonne_valide(etat: Dict, colonne: int) -> bool:
    """!
    @brief Vérifie si on a le droit de jouer dans une colonne donnée.
    
    @param etat (Dict) L'état actuel du jeu.
    @param colonne (int) L'index de la colonne à vérifier.
    
    @return (bool) True si la colonne existe et n'est pas pleine.
    
    @pre L'état doit être initialisé.
    @post Aucune modification de l'état.
    """
    # Vérifie si l'index est hors des limites (trop à gauche ou trop à droite)
    if colonne < 0 or colonne >= etat["cols"]: return False
    
    # Vérifie si la colonne est pleine (si la case du haut est vide, c'est bon)
    return etat["plateau"][0][colonne] == c.CASE_VIDE

def obtenir_coups_possibles(etat: Dict) -> List[int]:
    """!
    @brief Retourne la liste de toutes les colonnes jouables.
    
    @param etat (Dict) L'état actuel du jeu.
    
    @return (List[int]) Liste des indices de colonnes valides.
    
    @post Aucune modification de l'état.
    """
    # Utilise une compréhension de liste pour filtrer les colonnes valides
    return [col for col in range(etat["cols"]) if est_colonne_valide(etat, col)]

def jouer_coup(etat: Dict, colonne: int, joueur: int, est_historique: bool = True) -> bool:
    """!
    @brief Insère un pion dans la grille en appliquant la gravité et met à jour l'état.
    
    @param etat (Dict) État du jeu (sera modifié).
    @param colonne (int) Colonne choisie.
    @param joueur (int) ID du joueur.
    @param est_historique (bool) Si True, sauvegarde le coup pour Undo/Redo.
    
    @return (bool) True si le coup a réussi, False si la colonne était pleine.
    
    @pre La colonne doit être valide (ou géré par le retour False).
    @post Le plateau est modifié, le tour passe au suivant. Si est_historique=True, la pile 'redo' est vidée.
    """
    # Si la colonne est invalide ou pleine, on arrête l'exécution
    if not est_colonne_valide(etat, colonne): return False

    plateau = etat["plateau"] # Création d'un alias pour simplifier la lecture
    
    # on part du bas (lignes-1) vers le haut (0)
    for l in range(etat["lignes"] - 1, -1, -1):
        # On cherche la première case vide
        if plateau[l][colonne] == c.CASE_VIDE:
            plateau[l][colonne] = joueur # On pose le pion
            
            # Si le coup doit être enregistré dans l'historique
            if est_historique:
                etat["historique"].append((colonne, joueur)) # Ajout à la pile Undo
                etat["historique_redo"].clear() # Le futur est effacé car on change l'histoire

            verifier_etat_jeu(etat, joueur) # On vérifie si ce coup est gagnant
            changer_tour(etat) # C'est a l'adversaire de jouer
            return True # Le coup s'est bien déroulé
            
    return False 

def annuler_dernier_coup(etat: Dict) -> bool:
    """!
    @brief Annule le dernier coup joué (Fonctionnalité Undo).
    
    @param etat (Dict) L'état actuel du jeu.
    
    @return (bool) True si l'annulation a réussi, False si l'historique est vide.
    
    @post Le dernier pion posé est retiré, le coup passe dans 'redo', statuts de fin réinitialisés.
    """
    # Si l'historique est vide, il n'y a rien à annuler
    if not etat["historique"]: return False
    
    # On retire le dernier coup de la pile historique
    colonne, joueur = etat["historique"].pop()
    
    # On le pousse dans la pile Redo pour pouvoir le refaire plus tard
    etat["historique_redo"].append((colonne, joueur))
    
    plateau = etat["plateau"] # Alias
    # On cherche le pion le plus haut de cette colonne pour l'enlever
    for l in range(etat["lignes"]):
        if plateau[l][colonne] != c.CASE_VIDE:
            plateau[l][colonne] = c.CASE_VIDE # On vide la case
            break # On arrête dès qu'on a trouvé le pion
            
    # Comme on revient en arrière, la partie n'est plus terminée
    etat["gagnant"] = None
    etat["match_nul"] = False
    etat["jeu_termine"] = False
    
    # On rend la main au joueur qui avait joué ce coup
    etat["joueur_courant"] = joueur
    return True # Succès

def refaire_coup_annule(etat: Dict) -> bool:
    """!
    @brief Rétablit un coup précédemment annulé (Fonctionnalité Redo).
    
    @param etat (Dict) L'état actuel du jeu.
    
    @return (bool) True si le rétablissement a réussi, False sinon.
    
    @pre La liste 'historique_redo' ne doit pas être vide.
    @post Le pion est remis sur le plateau, le coup repasse de 'historique_redo' vers 'historique'.
    """
    # Si la pile Redo est vide, on ne peut rien refaire
    if not etat["historique_redo"]: return False
    
    # On récupère le coup en attente
    colonne, joueur = etat["historique_redo"].pop()
    
    plateau = etat["plateau"] # Alias
    # On rejoue le coup manuellement (gravité) sans effacer le Redo
    for l in range(etat["lignes"] - 1, -1, -1):
        if plateau[l][colonne] == c.CASE_VIDE:
            plateau[l][colonne] = joueur # On remet le pion
            etat["historique"].append((colonne, joueur)) # On le remet dans l'historique actif
            
            verifier_etat_jeu(etat, joueur) # On revérifie l'état de la partie
            changer_tour(etat) # On change le tour
            return True # Succès
    return False # Échec (ne devrait pas arriver)

def verifier_etat_jeu(etat: Dict, joueur: int):
    """!
    @brief Vérifie si la partie est terminée (Victoire ou Nul) et met à jour les indicateurs.
    
    @param etat (Dict) L'état actuel du jeu.
    @param joueur (int) L'identifiant du joueur qui vient de jouer.
    
    @post 'jeu_termine', 'gagnant' ou 'match_nul' peuvent être modifiés.
    """
    # Si la fonction de victoire retourne Vrai
    if verifier_victoire(etat, joueur):
        etat["gagnant"] = joueur # On enregistre le gagnant
        etat["jeu_termine"] = True # On marque la fin du jeu
    # Sinon, si la grille est pleine
    elif est_grille_pleine(etat):
        etat["match_nul"] = True # C'est un match nul
        etat["jeu_termine"] = True # On marque la fin du jeu

def changer_tour(etat: Dict):
    """!
    @brief Alterne le joueur courant.
    
    @param etat (Dict) L'état actuel du jeu.
    
    @post 'joueur_courant' change de valeur (1 -> 2 ou 2 -> 1).
    """
    # On ne change le tour que si la partie continue
    if not etat["jeu_termine"]:
        # Opération ternaire pour basculer le joueur courant
        etat["joueur_courant"] = c.JOUEUR_ORDI if etat["joueur_courant"] == c.JOUEUR_HUMAIN else c.JOUEUR_HUMAIN

def est_grille_pleine(etat: Dict) -> bool:
    """!
    @brief Vérifie si le plateau est entièrement rempli.
    
    @param etat (Dict) L'état actuel du jeu.
    
    @return (bool) True si pleine.
    """
    # On vérifie la case du haut de chaque colonne
    for col in range(etat["cols"]):
        # Si au moins une case du haut est vide, la grille n'est pas pleine
        if etat["plateau"][0][col] == c.CASE_VIDE: return False
    return True # Toutes les colonnes sont pleines

def verifier_victoire(etat: Dict, joueur: int) -> bool:
    """!
    @brief Algorithme principal vérifiant si le joueur a aligné 'n' pions.
    
    @param etat (Dict) L'état actuel du jeu.
    @param joueur (int) L'identifiant du joueur.
    
    @return (bool) True si victoire détectée.
    """
    P = etat["plateau"]       # Alias Grille
    L = etat["lignes"]        # Alias Lignes
    C = etat["cols"]          # Alias Colonnes
    N = etat["n_victoire"]    # Alias Nombre à aligner

    # 1. Vérification Horizontale (-)
    for l in range(L): # Parcours des lignes
        for c_i in range(C - N + 1): # Parcours des colonnes 
            # Vérifie si N cases consécutives contiennent le pion du joueur
            if all(P[l][c_i+k] == joueur for k in range(N)): return True

    # 2. Vérification Verticale (|)
    for l in range(L - N + 1): # Parcours limité en hauteur
        for c_i in range(C): # Parcours des colonnes
            # Vérifie l'alignement vertical
            if all(P[l+k][c_i] == joueur for k in range(N)): return True

    # 3. Diagonale Descendante (\)
    for l in range(L - N + 1): # Lignes valides
        for c_i in range(C - N + 1): # Colonnes valides
            # Vérifie diagonale (l et c augmentent)
            if all(P[l+k][c_i+k] == joueur for k in range(N)): return True

    # 4. Diagonale Montante (/)
    for l in range(N - 1, L): # On part d'assez bas pour pouvoir monter
        for c_i in range(C - N + 1): # Colonnes valides
            # Vérifie diagonale (l diminue, c augmente)
            if all(P[l-k][c_i+k] == joueur for k in range(N)): return True
            
    return False # Aucun alignement trouvé

def copier_etat(etat: Dict) -> Dict:
    """!
    @brief Crée une copie profonde (Deep Copy) de l'état du jeu.
    
    @param etat (Dict) L'état actuel du jeu.
    
    @return (Dict) Une copie indépendante.
    
    @post Toute modification sur la sortie n'affecte pas l'entrée.
    """
    new_etat = etat.copy() # Copie superficielle du dictionnaire
    
    # Copie profonde obligatoire de la grille 
    # Sinon l'IA modifierait le vrai plateau pendant ses calculs 
    new_etat["plateau"] = [l[:] for l in etat["plateau"]]
    
    return new_etat # Retourne le nouvel état