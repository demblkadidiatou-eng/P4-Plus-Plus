## @package ia
#  @brief Contient l'Intelligence Artificielle du jeu.
#  @details Il implémente l'algorithme Min-Max pour déterminer le meilleur coup possible
#  selon une profondeur de recherche donnée.

import random
import constantes as c
import modele as m

def evaluer_fenetre(fenetre: list, joueur: int, n: int) -> int:
    """!
    @brief Heuristique locale qui attribue un score à un alignement de cases.
    
    @param fenetre (list) Une liste d'entiers représentant une portion de ligne ou colonne.
    @param joueur (int) L'identifiant du joueur pour qui on évalue.
    @param n (int) L'objectif d'alignement.
    
    @return (int) Score positif ou négatif.
    
    @pre La fenêtre doit avoir une taille égale à n.
    """
    score = 0
    # On détermine qui est l'adversaire
    adv = c.JOUEUR_HUMAIN if joueur == c.JOUEUR_ORDI else c.JOUEUR_ORDI
    
    # On compte les occurrences dans cette fenêtre de 4 cases
    nb_j = fenetre.count(joueur)         # Pions du joueur
    nb_vide = fenetre.count(c.CASE_VIDE) # Cases vides
    nb_adv = fenetre.count(adv)          # Pions de l'adversaire

    # Attribution des points pour l'attaque
    if nb_j == n: 
        score += 100 # Victoire immédiate
    elif nb_j == n-1 and nb_vide == 1: 
        score += 5   # Menace forte
    elif nb_j == n-2 and nb_vide == 2: 
        score += 2   # Début de construction

    # Attribution des points pour la défense
    # Si l'adversaire a 3 pions et 1 vide, c'est dangereux, on pénalise cette situation
    if nb_adv == n-1 and nb_vide == 1: 
        score -= 4 
        
    return score

def evaluer_position(etat: dict, joueur: int) -> int:
    """!
    @brief Évalue la qualité globale du plateau pour un joueur donné.
    
    @param etat (dict) L'état actuel du jeu.
    @param joueur (int) L'identifiant du joueur.
    
    @return (int) Score global de la position.
    """
    score = 0
    plateau = etat["plateau"] # Alias
    N = etat["n_victoire"]    # Alias
    
    # Stratégie 1 : Contrôle du Centre
    # On récupère la colonne centrale
    col_center = [r[etat["cols"]//2] for r in plateau]
    # On ajoute des points pour chaque pion au centre
    score += col_center.count(joueur) * 3

    # Stratégie 2 : Analyse des fenêtres
    # On parcourt toutes les lignes
    for l in range(etat["lignes"]):
        # On parcourt les segments de N cases
        for col in range(etat["cols"] - N + 1):
            # On extrait la fenêtre
            fenetre = plateau[l][col:col+N]
            # On ajoute l'évaluation de cette fenêtre au score total
            score += evaluer_fenetre(fenetre, joueur, N)
            
    
    return score

def min_max(etat: dict, profondeur: int, maximisant: bool, alpha: float = -1000000000, beta: float = 1000000000) -> tuple:
    """!
    @brief Algorithme Min-Max avec élagage Alpha-Bêta.
    
    @param etat (dict) Dictionnaire représentant l'état du jeu.
    @param profondeur (int) Entier représentant le nombre de niveaux à explorer.
    @param maximisant (bool) Booléen : True pour l'IA, False pour l'adversaire.
    @param alpha (float) Valeur float pour la borne inférieure de l'élagage.
    @param beta (float) Valeur float pour la borne supérieure de l'élagage.
    
    @return (tuple) Un tuple (int, float) contenant la colonne choisie et son score.
    """
    # Appelle la fonction du module modele pour récupérer la liste des colonnes jouables
    coups = m.obtenir_coups_possibles(etat)
    
    # Calcule l'indice entier du milieu de la grille (ex: 7 // 2 = 3)
    milieu = etat["cols"] // 2
    
    # Trie la liste 'coups' en place selon la distance absolue par rapport à 'milieu'
    coups.sort(key=lambda x: abs(x - milieu))

    # Évalue si la variable 'jeu_termine' est Vraie OU si la liste 'coups' est vide
    term = etat["jeu_termine"] or not coups
    
    # Vérifie si la profondeur est à 0 OU si la condition de terminaison 'term' est Vraie
    if profondeur == 0 or term:
        # Vérifie si le gagnant enregistré dans l'état est l'ordinateur
        if etat["gagnant"] == c.JOUEUR_ORDI:
            # Retourne None et un score positif élevé additionné de la profondeur courante
            return (None, 1000000 + profondeur)
        
        # Vérifie si le gagnant enregistré dans l'état est l'humain
        if etat["gagnant"] == c.JOUEUR_HUMAIN:
            # Retourne None et un score négatif élevé soustrait de la profondeur courante
            return (None, -1000000 - profondeur)
            
        # Appelle la fonction d'évaluation statique et retourne son résultat
        return (None, evaluer_position(etat, c.JOUEUR_ORDI))

    # Vérifie si le booléen 'maximisant' est True (Tour de l'IA)
    if maximisant:
        # Initialise la variable locale v_max à moins l'infini
        v_max = -c.INFINI
        # Sélectionne un élément aléatoire dans 'coups' pour initialiser 'best'
        best = random.choice(coups)
        
        # Démarre une boucle pour chaque élément 'col' dans la liste 'coups'
        for col in coups:
            # Crée une copie profonde du dictionnaire 'etat' dans 'sim'
            sim = m.copier_etat(etat)
            # Appelle la fonction jouer_coup sur la copie 'sim' pour le JOUEUR_ORDI
            m.jouer_coup(sim, col, c.JOUEUR_ORDI, False)
            
            # Appelle récursivement min_max, décrémente profondeur, inverse maximisant (False)
            # Récupère uniquement le second élément du tuple retourné (le score)
            score = min_max(sim, profondeur-1, False, alpha, beta)[1]
            
            # Compare si le score retourné est strictement supérieur à v_max
            if score > v_max:
                # Met à jour v_max avec score et best avec col
                v_max, best = score, col
            
            # Met à jour alpha avec le maximum entre la valeur actuelle d'alpha et v_max
            alpha = max(alpha, v_max)
            
            # Compare si beta est inférieur ou égal à alpha
            if beta <= alpha:
                # Interrompt immédiatement la boucle for (Break)
                break 
        
        # Retourne le tuple contenant la meilleure colonne et le score maximum trouvé
        return best, v_max

    # Sinon (Si 'maximisant' est False, Tour de l'Humain)
    else:
        # Initialise la variable locale v_min à plus l'infini
        v_min = c.INFINI
        # Sélectionne un élément aléatoire dans 'coups' pour initialiser 'best'
        best = random.choice(coups)
        
        # Démarre une boucle pour chaque élément 'col' dans la liste 'coups'
        for col in coups:
            # Crée une copie profonde du dictionnaire 'etat' dans 'sim'
            sim = m.copier_etat(etat)
            # Appelle la fonction jouer_coup sur la copie 'sim' pour le JOUEUR_HUMAIN
            m.jouer_coup(sim, col, c.JOUEUR_HUMAIN, False)
            
            # Appelle récursivement min_max, décrémente profondeur, inverse maximisant (True)
            # Récupère uniquement le second élément du tuple retourné (le score)
            score = min_max(sim, profondeur-1, True, alpha, beta)[1]
            
            # Compare si le score retourné est strictement inférieur à v_min
            if score < v_min:
                # Met à jour v_min avec score et best avec col
                v_min, best = score, col
                
            # Met à jour beta avec le minimum entre la valeur actuelle de beta et v_min
            beta = min(beta, v_min)
            
            # Compare si beta est inférieur ou égal à alpha
            if beta <= alpha:
                # Interrompt immédiatement la boucle for (Break)
                break
        
        # Retourne le tuple contenant la meilleure colonne et le score minimum trouvé
        return best, v_min

def obtenir_meilleur_coup(etat: dict) -> int:
    """!
    @brief Point d'entrée pour l'IA. Lance l'algo MinMax avec la profondeur configurée.
    
    @param etat (dict) L'état actuel du jeu.
    
    @return (int) Index de la colonne choisie par l'IA.
    """
    # Le niveau de difficulté choisi dans la config définit la profondeur de l'arbre
    profondeur = etat["niveau_ia"]
    
    # On lance l'algorithme Min-Max en mode Maximisant
    coup, _ = min_max(etat, profondeur, True)
    
    return coup