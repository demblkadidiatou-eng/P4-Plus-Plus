## @package main_application_project
#  @brief Point d'entrée du programme .
#  @details gère le flux de l'application dans une fenêtre unique.

import math
import tkinter as tk
from tkinter import messagebox
from typing import Optional, Dict

import constantes as c
import modele as m
import vue as v
import ia

#  VARIABLES GLOBALES 
# Maintiennent l'état global de l'application
root: Optional[tk.Tk] = None        # Référence à la fenêtre principale
etat_jeu: Dict = {}                 # État du modèle (plateau, tour, score...)
canvas: Optional[tk.Canvas] = None  # Référence au canvas pour le rafraîchissement
label_info: Optional[tk.Label] = None # Référence au label pour les messages

# LOGIQUE DE NAVIGATION 

def naviguer_vers_accueil() -> None:
    """!
    @brief Bascule l'affichage vers l'écran d'accueil.
    
    @return (None) Aucune valeur retournée.
    
    @post L'écran d'accueil est affiché.
    """
    if root:
        # Appelle la vue accueil et lui donne le callback pour aller vers la config
        v.dessiner_accueil(root, naviguer_vers_config)

def naviguer_vers_config() -> None:
    """!
    @brief Bascule l'affichage vers l'écran de configuration.
    
    @return (None) Aucune valeur retournée.
    
    @post L'écran de configuration est affiché.
    """
    if root:
        # Appelle la vue config avec les callbacks de validation et de retour
        v.dessiner_configuration(root, lancer_jeu, naviguer_vers_accueil)

def lancer_jeu(config: Dict) -> None:
    """!
    @brief Initialise la partie et bascule vers l'écran de jeu.
    
    @param config (Dict) Les paramètres validés (lignes, cols, n_align, niv_ia, commence).
    
    @return (None) Aucune valeur retournée.
    
    @post L'état du jeu est initialisé. Si l'IA commence, elle joue automatiquement.
    """
    global etat_jeu, canvas, label_info
    
    # On récupère le choix du joueur qui commence (Défini dans la Vue)
    joueur_depart = config["commence"]
    
    # 1. création de la grille vide
    etat_jeu = m.initialiser_jeu(
        config["lignes"], 
        config["cols"], 
        config["n_align"], 
        config["niv_ia"], 
        joueur_depart # On passe le joueur choisi au modèle
    )
    
    # 2. Dessin de l'interface et récupération des widgets
    if root:
        canvas, label_info = v.dessiner_jeu(root, etat_jeu, action_undo, action_redo, confirmer_quitter)
        # Premier affichage de la grille vide
        v.dessiner_grille(canvas, etat_jeu)
        # Liaison du clic gauche à la fonction de gestion
        canvas.bind("<Button-1>", gestion_clic)
        
        # 3. Gestion du premier tour
        if joueur_depart == c.JOUEUR_HUMAIN:
            # Si c'est l'humain , on lui dit de jouer
            v.update_info(label_info, "À vous de jouer !", c.COULEUR_J1)
        else:
            # Si c'est l'ordinateur, on affiche un message et on lance l'IA après un court délai
            v.update_info(label_info, "L'IA commence...", c.COULEUR_J2)
            root.after(500, tour_ia)

def confirmer_quitter() -> None:
    """!
    @brief Demande confirmation pour quitter la partie en cours.
    
    @return (None) Aucune valeur retournée.
    
    @post Si confirmé, retour à l'accueil.
    """
    # Popup de confirmation
    if messagebox.askyesno("Quitter", "Voulez-vous vraiment quitter la partie en cours ?"):
        naviguer_vers_accueil()

# ACTIONS DU JEU (CALLBACKS)

def action_undo() -> None:
    """!
    @brief Logique d'annulation des coups (Undo).
    
    @return (None) Aucune valeur retournée.
    
    @post L'état recule d'un nombre de coups adapté au tour en cours.
    """
    global etat_jeu
    nombre_annulations = 0
    
    # Si c'est à l'humain de jouer et que le jeu continue, c'est que l'IA vient de jouer.
    # On doit annuler le coup de l'IA ET le coup précédent de l'humain.
    if not etat_jeu["jeu_termine"] and etat_jeu["joueur_courant"] == c.JOUEUR_HUMAIN:
        nombre_annulations = 2
    
    # Cas particulier : Si c'est à l'IA de jouer (donc l'humain vient de jouer), 
    # ou si la partie est finie, on annule simplement le dernier coup.
    # Note : Si l'IA commence la partie et que l'humain fait Undo immédiatement,
    # le modèle gère l'historique vide sans planter.
    else:
        nombre_annulations = 1
        
    fait = False
    for _ in range(nombre_annulations):
        if m.annuler_dernier_coup(etat_jeu):
            fait = True
            
    # Si une annulation a réussi, on rafraîchit l'affichage
    if fait and canvas and label_info:
        v.dessiner_grille(canvas, etat_jeu)
        
        # On met à jour le message selon à qui c'est le tour maintenant
        cur = etat_jeu["joueur_courant"]
        if cur == c.JOUEUR_HUMAIN:
            v.update_info(label_info, "À vous de jouer !", c.COULEUR_J1)
        else:
            # Si l'undo nous ramène au tour de l'IA ,
            # on laisse l'utilisateur décider de la suite (Redo ou attendre).
            v.update_info(label_info, "Retour arrière effectué.", "white")

def action_redo() -> None:
    """!
    @brief Logique de rétablissement des coups (Redo).
    
    @return (None) Aucune valeur retournée.
    
    @post Le coup est rétabli. Si cela donne la main à l'IA, elle joue.
    """
    # On tente de refaire le coup
    if m.refaire_coup_annule(etat_jeu) and canvas and label_info:
        v.dessiner_grille(canvas, etat_jeu)
        v.update_info(label_info, "Coup rétabli.")
        
        # Si le coup rétabli redonne la main à l'IA et que le jeu n'est pas fini, on la déclenche
        if etat_jeu["joueur_courant"] == c.JOUEUR_ORDI and not etat_jeu["jeu_termine"] and root:
            root.after(500, tour_ia)

def gestion_clic(event: tk.Event) -> None:
    """!
    @brief Gère l'interaction joueur (clic).
    
    @param event (tk.Event) L'événement clic souris.
    
    @return (None) Aucune valeur retournée.
    
    @pre C'est au tour de l'humain.
    """
    global etat_jeu
    # Vérifie si le jeu est fini ou si ce n'est pas le tour de l'humain
    if etat_jeu["jeu_termine"] or etat_jeu["joueur_courant"] != c.JOUEUR_HUMAIN:
        return

    # Conversion de la position X de la souris en index de colonne
    col = int(math.floor(event.x / c.TAILLE_CASE))
    
    # Tentative de jouer le coup dans le modèle
    if m.jouer_coup(etat_jeu, col, c.JOUEUR_HUMAIN):
        # Si valide, on met à jour l'affichage
        if canvas:
            v.dessiner_grille(canvas, etat_jeu)
        
        # Vérification de la victoire
        if etat_jeu["jeu_termine"]:
            fin_partie()
        elif root and label_info:
            # Sinon, c'est au tour de l'IA (petit délai pour l'expérience utilisateur)
            v.update_info(label_info, "L'IA réfléchit...", c.COULEUR_J2)
            root.after(100, tour_ia)

def tour_ia() -> None:
    """!
    @brief Lance le calcul et le jeu de l'IA.
    
    @return (None) Aucune valeur retournée.
    
    @pre C'est au tour de l'IA.
    """
    # Appel à l'IA pour obtenir le meilleur coup
    col = ia.obtenir_meilleur_coup(etat_jeu)
    
    if col is not None:
        # L'IA joue le coup
        m.jouer_coup(etat_jeu, col, c.JOUEUR_ORDI)
        if canvas:
            v.dessiner_grille(canvas, etat_jeu)
        
        # Vérification de fin de partie
        if etat_jeu["jeu_termine"]:
            fin_partie()
        elif label_info:
            v.update_info(label_info, "À vous de jouer !", c.COULEUR_J1)

def fin_partie() -> None:
    """!
    @brief Affiche le message de fin de partie.
    
    @return (None) Aucune valeur retournée.
    """
    g = etat_jeu["gagnant"]
    msg = "Match Nul !"
    clr = "white"
    
    # Détermination du message et de la couleur selon le vainqueur
    if g == c.JOUEUR_HUMAIN: 
        msg = "VICTOIRE !"
        clr = c.COULEUR_J1
    elif g == c.JOUEUR_ORDI: 
        msg = "DÉFAITE..."
        clr = c.COULEUR_J2
    
    if label_info:
        v.update_info(label_info, msg, clr)
    # Affichage d'un message de fin de partie
    messagebox.showinfo("Fin de partie", f"{msg}\nUtilisez le bouton 'Quitter' pour revenir au menu.")

def main() -> None:
    """!
    @brief Fonction principale.
    
    @return (None) Aucune valeur retournée.
    
    @post L'application est lancée.
    """
    global root
    # Création de la fenêtre racine unique
    root = tk.Tk()
    
    # Configuration initiale
    v.configurer_fenetre_principale(root)
    
    # Lancement du premier écran
    naviguer_vers_accueil()
    
    # Boucle principale Tkinter
    root.mainloop()

if __name__ == "__main__":
    main()