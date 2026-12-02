# ---------------------------------------------------------
# TP 2 - PyBot IA : fichier de départ pour les étudiants
# Nom(s) et prénom(s) :Andres David Caicedo Marquez
# Groupe : 05
# Date : 2026-12-02
# Variables d'entrée : message, sentiment, prenom, choix, question, message
# Variables de sortie : conseil, historique,
#                       nb_questions, nb_analyses, nb_conseils, reponse_sentiment
#                       interactions, mot_cle, nb_positif, nb_negatif, conseil_choisi
# ---------------------------------------------------------

import random

# Listes fournies dans l'énoncé.
mots_positifs = ["bien", "super", "excellent", "heureux"]
mots_negatifs = ["mal", "triste", "mauvais", "difficile"]
conseils = [
    "Testez votre code régulièrement.",
    "Protégez vos données personnelles.",
    "Vérifiez les réponses produites par une IA.",
    "Utilisez des noms de variables significatifs.",
    "Prenez des pauses pendant votre travail."
]


def afficher_menu():
    print("========= PYBOT IA =========")
    print("1. Poser une question à PyBot")
    print("2. Analyser le sentiment d'un message")
    print("3. Obtenir un conseil intelligent")
    print("4. Consulter l'historique")
    print("5. Afficher les statistiques")
    print("6. Quitter")


# 2. Avec argument, avec retour : retourner une réponse prédéfinie.
def repondre_question(question):

    question = question.lower()
    mots = question.split()  # On divise la phrase en mots

    # Parcourt les mots dans l'ordre exact où l'utilisateur les a écrits.
    for mot in mots:
        if "python" in mot:
            mot_cle = "Python est un langage de programmation très utilisé en IA."
        elif "ia" in mot:
            mot_cle = "L'intelligence artificielle permet d'automatiser certaines tâches."
        elif "securite" in mot:
            mot_cle = "Il est important de protéger vos données personnelles."
        elif "bonjour" in mot:
            mot_cle = "Bonjour ! Comment puis-je vous aider ?"
        else:
            mot_cle = "Désolé, je ne connais pas encore la réponse."
    
    return mot_cle
    

# 3. Sans argument, avec retour : choisir un conseil au hasard.
def generer_conseil():
    # TODO : utiliser random.choice(conseils) et retourner le conseil.
    return random.choice(conseils)


# 4. Avec argument, avec retour : analyser un sentiment.
def analyser_sentiment(message):
    # TODO : convertir le message en minuscules.
    # Parcourir les listes mots_positifs et mots_negatifs avec for.
    # Compter chaque mot de liste présent une seule fois.
    # Afficher les deux compteurs dans cette fonction.
    # Retourner UNIQUEMENT "POSITIF", "NÉGATIF" ou "NEUTRE".
    nb_positif = 0
    nb_negatif = 0
    reponse_sentiment = ""
    message = message.lower().split()
    
    for i in mots_positifs:
        if i in message:
            nb_positif += 1

    for j in mots_negatifs:    
        if j in message:
            nb_negatif += 1
    
    print(f"Positifs: {nb_positif}")
    print(f"Negatifs: {nb_negatif}")

    if nb_positif > nb_negatif:
        reponse_sentiment = 'POSITIF'
    elif nb_negatif > nb_positif:
        reponse_sentiment = 'NÉGATIF'
    else:
        reponse_sentiment = 'NEUTRE'

    return reponse_sentiment

# 5. Avec argument, sans retour : afficher l'historique.
def afficher_historique(historique):
    # TODO : afficher les entrées, ou signaler un historique vide.
    print('**************************  VOTRE HISTORIQUE  *******************')
    for i in historique:
        print(i)
    
    print('**************************  FIN HISTORIQUE  *******************')



# 6. Avec arguments, sans retour : afficher les statistiques.
def afficher_statistiques(nb_questions, nb_analyses, nb_conseils):
    # TODO : afficher les trois compteurs et le total.
    interactions = nb_questions + nb_analyses + nb_conseils
    print('conseils', nb_conseils)
    print('Analyse:', nb_analyses)
    print('Question : ', nb_questions)
    print('Total des interactions', interactions )


# ==================== PROGRAMME PRINCIPAL ====================

# TODO : demander le prénom et afficher un accueil personnalisé.
# --- Programme principal (Partie A) ---

prenom = input("Entrez votre prénom : ")
print(f"\nBonjour {prenom} ! Bienvenue dans PyBot IA Fait par Andres.\n")

historique = []

choix = 0

while choix != 6:
    afficher_menu()
    choix = int(input("Votre choix : "))
    
    if choix == 1:
        print("\n[Option 1 sélectionnée]\n")
        question = input("Poser une question à PyBot? ")
        # Ici on appellera repondre_question(question)
        print(repondre_question(question))
        historique.append(['Question : ', question.lower()])
        
    elif choix == 2:
        print("\n[Option 2 sélectionnée]\n")
        
        # 1. Pedir el mensaje al usuario
        message = input("Entrez votre message : ")
        
        # 2. Llamar a la función (que imprime los contadores y retorna el sentimiento)
        sentiment = analyser_sentiment(message)
        
        # 3. Mostrar el sentimiento detectado
        print(f"Sentiment détecté : {sentiment}")
        
        # 4. Guardar una entrada descriptive en el historial
        historique.append(['Analyse: ', sentiment])

    elif choix == 3:
        # Ici on appellera generer_conseil()
        print("\n[Option 3 sélectionnée]\n")


        # 1. Elegir un consejo al azar y mostrar el consejo en pantalla
        conseil_choisi = generer_conseil()
        print(f"Conseil : {conseil_choisi}")
        historique.append(['Conseil : ', conseil_choisi])


    elif choix == 4:
        # Ici on appellera afficher_historique(historique)
        print("\n[Option 4 sélectionnée]\n")
        afficher_historique(historique)
        
    elif choix == 5:
        # Ici on appellera afficher_statistiques(...)
        print("\n[Option 5 sélectionnée]\n")
        
        nb_conseils = 0
        nb_analyses = 0
        nb_questions = 0
        interactions = 0

        if historique == []:
            print('L\'historique est vide, svp choissisez un des autres options')
        else:
            for i in historique:
                if i[0] == 'Conseil : ':
                    nb_conseils += 1
                elif i[0] == 'Analyse: ':
                    nb_analyses += 1
                elif i[0] == 'Question : ':
                    nb_questions += 1
            afficher_statistiques(nb_questions, nb_analyses, nb_conseils)
                    
        
    elif choix == 6:
        print("\n[Option 6 sélectionnée]\n")
        print(f"\nAu revoir {prenom} ! Merci d'avoir utilisé PyBot IA.")
        
    else:
        print("\nErreur : Veuillez choisir un nombre entre 1 et 6.\n")
