## @package vue
#  @brief Gère l'Interface Homme-Machine (IHM) de manière continue.
#  @details Ce module fournit des fonctions pour afficher les différents écrans
#  (Accueil, Config, Jeu) dans la fenêtre principale unique fournie par le Main.

import tkinter as tk
from tkinter import messagebox
from typing import Callable, Dict, Tuple, Optional
import random  # Ajouté pour la sélection aléatoire des noms
import constantes as c

# CONFIGURATION DES POLICES & STYLES 

## Police pour les grands titres
FONT_TITRE = ("Helvetica", 24, "bold")
## Police pour les sous-titres
FONT_SOUS_TITRE = ("Helvetica", 14)
## Police pour le texte standard
FONT_NORMAL = ("Arial", 11)

## Style standard des boutons (Vert Turquoise)
STYLE_BTN = {
    "font": ("Arial", 12, "bold"), 
    "bg": c.COULEUR_BOUTON, 
    "fg": c.COULEUR_BOUTON_TEXTE, 
    "bd": 0, 
    "padx": 20, 
    "pady": 10, 
    "cursor": "hand2"
}

## Style pour les boutons de navigation "Retour" et "Quitter"
#  @details Identique au style standard (Vert) selon la demande utilisateur.
STYLE_BTN_DANGER = {
    "font": ("Arial", 10, "bold"), 
    "bg": c.COULEUR_BOUTON,        # Vert standard
    "fg": c.COULEUR_BOUTON_TEXTE, 
    "bd": 0, 
    "padx": 15, 
    "pady": 8, 
    "cursor": "hand2"
}

def nettoyer_fenetre(root: tk.Tk) -> None:
    """!
    @brief Utilitaire pour effacer tout le contenu de la fenêtre avant de changer d'écran.
    
    @param root (tk.Tk) L'objet fenêtre principale dont on veut supprimer les widgets.
    
    @return (None) Aucune valeur retournée.
    
    @pre La fenêtre 'root' doit être initialisée et contenir des widgets.
    @post La fenêtre est vide (grise), prête à recevoir un nouvel écran.
    """
    # On parcourt la liste de tous les widgets enfants de la fenêtre
    for widget in root.winfo_children():
        # On détruit chaque widget pour libérer la mémoire et nettoyer l'affichage
        widget.destroy()

def configurer_fenetre_principale(root: tk.Tk) -> None:
    """!
    @brief Configure les dimensions, le titre et le centrage de la fenêtre unique.
    
    @param root (tk.Tk) L'objet fenêtre principale à configurer.
    
    @return (None) Aucune valeur retournée.
    
    @post La fenêtre est redimensionnée à 600x700 px, titrée et centrée sur l'écran.
    """
    root.title("P4++ - Polytech Tours")
    root.configure(bg=c.COULEUR_FOND_FENETRE)
    
    # Définition de la taille de la fenêtre
    w, h = 600, 700
    # Récupération de la taille de l'écran de l'utilisateur
    ws, hs = root.winfo_screenwidth(), root.winfo_screenheight()
    # Calcul des coordonnées X et Y pour centrer la fenêtre
    x, y = (ws/2) - (w/2), (hs/2) - (h/2)
    
    # Application de la géométrie
    root.geometry(f'{w}x{h}+{int(x)}+{int(y)}')

def dessiner_accueil(root: tk.Tk, callback_commencer: Callable[[], None]) -> None:
    """!
    @brief Dessine l'écran d'accueil dans la fenêtre existante.
    
    @param root (tk.Tk) La fenêtre principale.
    @param callback_commencer (Callable) La fonction du contrôleur à appeler lors du clic sur le bouton "Nouvelle Partie".
    
    @return (None) Aucune valeur retournée.
    
    @pre La fenêtre doit être nettoyée au préalable.
    @post L'écran d'accueil est affiché avec le titre, le bouton et les crédits (noms spécifiques).
    """
    nettoyer_fenetre(root)
    
    # Création d'un conteneur principal centré
    frame = tk.Frame(root, bg=c.COULEUR_FOND_FENETRE)
    frame.pack(expand=True)
    
    # Affichage du Titre
    tk.Label(frame, text="PUISSANCE 4++", font=("Helvetica", 30, "bold"), 
             bg=c.COULEUR_FOND_FENETRE, fg=c.COULEUR_BOUTON).pack(pady=20)
    
    # Affichage du sous-titre
    tk.Label(frame, text="Projet d'application", font=FONT_SOUS_TITRE, 
             bg=c.COULEUR_FOND_FENETRE, fg="white").pack(pady=10)
    
    # Bouton qui déclenche la navigation vers la configuration via le callback
    tk.Button(frame, text="NOUVELLE PARTIE", command=callback_commencer, **STYLE_BTN).pack(pady=40)
    
    #  LOGIQUE D'AFFICHAGE DES NOMS
    # Liste de noms imposée
    liste_noms = ["LY Mamadou", "DEMBELE Kadidiatou"]
    
    # Sélection de 2 noms uniques au hasard (même si la liste n'en a que 2, cela permet l'extension future)
    noms_choisis = random.sample(liste_noms, 2)
    
    # Formatage du texte
    texte_copyright = f"Développé par : {noms_choisis[0]} & {noms_choisis[1]}"
    
    # Affichage en bas de page avec style spécifique
    tk.Label(frame, text=texte_copyright, 
             font=("Arial", 14, "bold"),
             bg=c.COULEUR_FOND_FENETRE, 
             fg="#808080"                   # Couleur grise
             ).pack(side="bottom", pady=20)

def dessiner_configuration(root: tk.Tk, callback_valider: Callable[[dict], None], callback_retour: Callable[[], None]) -> None:
    """!
    @brief Dessine le formulaire de configuration de la partie.
    
    @details Contient des champs pour les dimensions, l'alignement, le niveau de l'IA et le choix du premier joueur.
    
    @param root (tk.Tk) La fenêtre principale.
    @param callback_valider (Callable[[dict], None]) Fonction appelée si la config est valide. Reçoit un dictionnaire.
    @param callback_retour (Callable[[], None]) Fonction appelée pour revenir à l'accueil.
    
    @return (None) Aucune valeur retournée.
    
    @post L'écran de configuration est affiché complet.
    """
    nettoyer_fenetre(root)
    
    # En-tête 
    frame_top = tk.Frame(root, bg=c.COULEUR_FOND_FENETRE)
    frame_top.pack(fill="x", padx=20, pady=20)
    
    # Bouton Retour 
    btn_retour = tk.Button(frame_top, text="⬅ Retour", command=callback_retour, **STYLE_BTN_DANGER)
    btn_retour.pack(side="left")
    
    # Titre de l'écran
    tk.Label(root, text="PARAMÈTRES", font=FONT_TITRE, 
             bg=c.COULEUR_FOND_FENETRE, fg="white").pack(pady=10)
    
    # Conteneur du formulaire
    frame_form = tk.Frame(root, bg=c.COULEUR_FOND_FENETRE)
    frame_form.pack(pady=10)

    #Variables de l'état 
    v_lignes = tk.IntVar(value=c.DEFAUT_LIGNES)
    v_cols = tk.IntVar(value=c.DEFAUT_COLS)
    v_align = tk.IntVar(value=c.DEFAUT_N_GAGNANT)
    v_niv = tk.IntVar(value=c.NIV_MOYEN)
    v_commence = tk.IntVar(value=c.JOUEUR_HUMAIN)
    
    #  Fonctions internes de construction de l'interface graphique
    
    def creer_champ(txt: str, var: tk.Variable) -> None:
        """!
        @brief (Interne) Crée une ligne contenant un Label et un Entry centré.
        
        @param txt (str) Le libellé du champ (ex: "Nombre de lignes").
        @param var (tk.Variable) La variable Tkinter associée au champ de saisie.
        
        @return (None)
        """
        sub = tk.Frame(frame_form, bg=c.COULEUR_FOND_FENETRE)
        sub.pack(pady=5, anchor="w")
        tk.Label(sub, text=txt, font=FONT_NORMAL, bg=c.COULEUR_FOND_FENETRE, fg="white", width=25, anchor="w").pack(side="left")
        tk.Entry(sub, textvariable=var, width=5, justify="center").pack(side="right")

    def creer_section_radio(titre: str, variable: tk.IntVar, options: list) -> None:
        """! 
        @brief (Interne) Crée un bloc de boutons radio précédé d'un titre.
        
        @param titre (str) Le titre de la section (ex: "Qui commence ?").
        @param variable (tk.IntVar) La variable Tkinter qui stockera le choix unique.
        @param options (list) Liste de tuples [(Texte_Affiche, Valeur_Interne), ...].
        
        @return (None)
        """
        tk.Label(frame_form, text=titre, font=("Arial", 12, "bold"), 
                 bg=c.COULEUR_FOND_FENETRE, fg=c.COULEUR_BOUTON).pack(pady=(20, 5), anchor="w")
        
        for texte, valeur in options:
            tk.Radiobutton(frame_form, text=texte, variable=variable, value=valeur, 
                           bg=c.COULEUR_FOND_FENETRE, fg="white", selectcolor=c.COULEUR_FOND_FENETRE,
                           activebackground=c.COULEUR_FOND_FENETRE, activeforeground="white",
                           font=FONT_NORMAL).pack(anchor="w")

    # Construction du formulaire

    # Section 1 : Paramètres de la grille (Titre ajouté selon demande)
    tk.Label(frame_form, text="Paramètres de la Grille :", font=("Arial", 12, "bold"), 
             bg=c.COULEUR_FOND_FENETRE, fg=c.COULEUR_BOUTON).pack(pady=(10, 5), anchor="w")

    creer_champ("Nombre de Lignes (4-10) :", v_lignes)
    creer_champ("Nombre de Colonnes (4-10) :", v_cols)
    creer_champ("Pions à aligner (≥ 3) :", v_align)
    
    # Section 2 : Difficulté
    creer_section_radio("Difficulté de l'IA :", v_niv, [
        ("Facile (Débutant)", c.NIV_FACILE),
        ("Moyen (Standard)", c.NIV_MOYEN),
        ("Difficile (Expert)", c.NIV_DIFFICILE)
    ])

    # Section 3 : Premier joueur
    creer_section_radio("Qui commence ?", v_commence, [
        ("Joueur Humain (Rouge)", c.JOUEUR_HUMAIN),
        ("Ordinateur (Jaune)", c.JOUEUR_ORDI)
    ])

    # Logique de validation 
    
    def verifier_et_envoyer() -> None:
        """!
        @brief (Interne) Vérifie la cohérence des données saisies et déclenche le callback.
        
        @return (None)
        
        @pre Les variables v_lignes, v_cols, v_align doivent contenir des entiers.
        @post Si erreur : Popup affichée. Si succès : callback_valider appelé avec le dict config.
        """
        # 1. Vérification dimensions (Bornes strictes 4-10)
        if not (4 <= v_lignes.get() <= 10 and 4 <= v_cols.get() <= 10):
            messagebox.showerror("Erreur", "Dimensions invalides (entre 4 et 10).")
            return
        
        # 2. Vérification alignement minimum
        if v_align.get() < 3:
            messagebox.showerror("Erreur", "Il faut aligner au moins 3 pions pour gagner !")
            return
        
        # 3. Vérification cohérence (Alignement <= Dimensions)
        if v_align.get() > v_lignes.get() and v_align.get() > v_cols.get():
             messagebox.showerror("Erreur", "L'objectif est plus grand que la grille !")
             return

        # Construction du dictionnaire de configuration final
        config = {
            "lignes": v_lignes.get(),
            "cols": v_cols.get(),
            "n_align": v_align.get(),
            "niv_ia": v_niv.get(),
            "commence": v_commence.get() # Inclut le choix du joueur
        }
        callback_valider(config)

    # Bouton de validation global
    tk.Button(root, text="LANCER LE JEU", command=verifier_et_envoyer, **STYLE_BTN).pack(side="bottom", pady=30)

def dessiner_jeu(root: tk.Tk, etat: Dict, callback_undo: Callable[[], None], callback_redo: Callable[[], None], callback_quitter: Callable[[], None]) -> Tuple[tk.Canvas, tk.Label]:
    """!
    @brief Dessine l'interface de jeu principale (Canvas + Contrôles).
    
    @param root (tk.Tk) La fenêtre principale.
    @param etat (Dict) L'état du jeu (nécessaire pour calculer la taille du canvas).
    @param callback_undo (Callable[[], None]) Fonction appelée par le bouton Annuler.
    @param callback_redo (Callable[[], None]) Fonction appelée par le bouton Refaire.
    @param callback_quitter (Callable[[], None]) Fonction appelée par le bouton Quitter.
    
    @return (Tuple[tk.Canvas, tk.Label]) Retourne le Canvas (pour dessiner) et le Label (pour info).
    
    @post L'interface de jeu remplace la précédente.
    """
    nettoyer_fenetre(root)
    
    # Barre supérieure
    frame_top = tk.Frame(root, bg=c.COULEUR_FOND_FENETRE)
    frame_top.pack(fill="x", padx=10, pady=10)
    
    # Bouton Quitter (Vert)
    btn_quit = tk.Button(frame_top, text="✖ Quitter", command=callback_quitter, **STYLE_BTN_DANGER)
    btn_quit.pack(side="left")
    
    # Label d'information central
    lbl_info = tk.Label(frame_top, text="Préparez-vous...", font=("Helvetica", 16, "bold"), 
                        bg=c.COULEUR_FOND_FENETRE, fg="white")
    lbl_info.pack(side="left", expand=True)
    
    #Zone de Jeu (Canvas)
    l, cols = etat["lignes"], etat["cols"]
    w = cols * c.TAILLE_CASE
    h = l * c.TAILLE_CASE
    
    canvas = tk.Canvas(root, width=w, height=h, bg=c.COULEUR_PLATEAU, highlightthickness=0)
    canvas.pack(padx=20, pady=10)
    
    #Barre inférieure (Contrôles)
    frame_btns = tk.Frame(root, bg=c.COULEUR_FOND_FENETRE)
    frame_btns.pack(fill="x", pady=20)
    
    # Bouton Undo
    btn_undo = tk.Button(frame_btns, text="⏪ ANNULER", command=callback_undo, 
                         bg="#95a5a6", fg="white", font=("Arial", 10, "bold"), relief="flat")
    btn_undo.pack(side="left", padx=20)
    
    # Bouton Redo
    btn_redo = tk.Button(frame_btns, text="REFAIRE ⏩", command=callback_redo, 
                         bg="#95a5a6", fg="white", font=("Arial", 10, "bold"), relief="flat")
    btn_redo.pack(side="right", padx=20)

    return canvas, lbl_info

def dessiner_grille(canvas: tk.Canvas, etat: Dict) -> None:
    """!
    @brief Redessine entièrement les pions sur le canvas existant.
    
    @param canvas (tk.Canvas) L'objet graphique où dessiner.
    @param etat (Dict) L'état actuel du jeu contenant la matrice du plateau.
    
    @return (None) Aucune valeur retournée.
    
    @post Le visuel correspond exactement aux données mémoire.
    """
    canvas.delete("all")
    plateau = etat["plateau"]
    for l in range(etat["lignes"]):
        for col in range(etat["cols"]):
            x0 = col * c.TAILLE_CASE #coordonnée horizontale de départ (gauche) de la case
            y0 = l * c.TAILLE_CASE # Ordonnée de départ
            x1 = x0 + c.TAILLE_CASE # Abscisse de fin
            y1 = y0 + c.TAILLE_CASE # Ordonnée de fin
            
            m = 8 # m' est l'espace vide qu'on laisse entre le bord de la case et le pion
                  #pour que les jetons ne soient pas tous collés les uns aux autres.
            val = plateau[l][col] # Extraction du jeton
            couleur = c.COULEUR_VIDE 
            
            if val == c.JOUEUR_HUMAIN: couleur = c.COULEUR_J1 # Attribution rouge
            elif val == c.JOUEUR_ORDI: couleur = c.COULEUR_J2 # Attribution jaune
            # On dessine le jeton rond en utilisant les coordonnées calculées moins la marge 'm'
            canvas.create_oval(x0+m, y0+m, x1-m, y1-m, fill=couleur, outline="")
    canvas.update()

def update_info(label: tk.Label, texte: str, couleur: str = "white") -> None:
    """!
    @brief Met à jour le texte du label d'information.
    
    @param label (tk.Label) Le widget label à modifier.
    @param texte (str) Le nouveau message à afficher.
    @param couleur (str) La couleur du texte .
    
    @return (None) Aucune valeur retournée.
    """
    if label:# Vérifie si l'objet label existe bien
        label.config(text=texte, fg=couleur) # Modifie le contenu et la couleur du texte