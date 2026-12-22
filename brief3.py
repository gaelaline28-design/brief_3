import pandas as pd

lecteurs = pd.read_csv("lecteurs.csv")
livres = pd.read_csv("livres.csv")
emprunts = pd.read_csv("emprunts.csv")
# print (lecteurs.head, emprunts.head, livres.head)

"""
__________________________________________
1/ Combien de lecteurs sont inscrits au total ?
____________________________________________
"""
# demande d'afficher le nombre de ligne dans le tableau "lecteurs"
# print (len(lecteurs))

"""
__________________________________________
2/ Combien d'emprunts ont été réalisés en tout ?
____________________________________________
"""
# affiche le nombre de ligne dans le tableau "emprunts"
# print (len(emprunts))

"""
__________________________________________
3/ Combien d'emprunts chaque lecteur a-t-il réalisés ?
____________________________________________
"""
emprunts_eleves = emprunts.merge(   # je mets dans la variable emprunts_eleves les tableaux emprunts et lecteur
    lecteurs,                       # je join le tableau "lecteurs" au tableau "notes"
    left_on="lecteur_id",           # grace à la PRIMARY KEY           
    right_on="id",                  # et la from key            
)
# mets dans la variable nb_emp_elev en groupant par nom le nombre de lignes
nb_emp_elev = emprunts_eleves.groupby("nom").size()

# affiche le nombre de ligne
# print(nb_emp_elev)

"""
__________________________________________
4/ Quels lecteurs ont emprunté plus de 3 livres ?
____________________________________________
"""
""" affiche le tableau nb_emp_elev, en réccupèrant le tableau  nb_emp_elev, créé précédemment, 
et en vérifiant si le nombre de livre emprunté est supérieur à 3"""
# print (nb_emp_elev[nb_emp_elev>3])

"""
__________________________________________
5/Pour chaque genre, combien d'exemplaires la 
médiathèque possède-t-elle au total ?
____________________________________________
"""
""" groupe le tableau livres, en fonction du genre, compte le nombre de livres, 
pour chaques genre, et mets dans le tableau 'nb_genre' """
nb_genre = livres.groupby("genre").size()

# affiche le nombre de chaque genre
# print(nb_genre)

"""
__________________________________________
6/ Quelle est la durée moyenne d'un emprunt 
(en jours), parmi ceux déjà rendus ?
____________________________________________
"""
# convertie les dates en format numérique (précédemment ils etaient en char)
emprunts  = pd.read_csv(
    "emprunts.csv", 
    parse_dates=["date_emprunt", "date_retour"]
)

# calcule les jours d'emprunts de chaque lignes
emprunts ["en_jours"]= emprunts["date_retour"] - emprunts["date_emprunt"]

# calcule la moyenne de tout les jours d'emprunts
# .mean() retire déjà automatiquement les dates sans retour (NaT)
moyenne = emprunts["en_jours"].dt.days.mean()

# affiche la moyenne
# print (moyenne)

"""
__________________________________________
7/ Quelle est la durée moyenne d'emprunt, 
lecteur par lecteur (parmi les emprunts déjà rendus) ?
____________________________________________
"""
"""fait la moyenne de chaque lecteurs (moyenne_lecteurs), en groupant la lecteur_id du tableau emprunts, 
les jour d'emprunts (var = en_jours)"""
moyenne_lecteurs = emprunts.groupby("lecteur_id")["en_jours"].mean()

# affiche la varriable moyenne_lecteurs
# print(moyenne_lecteurs)

"""
__________________________________________
8/ Classer les lecteurs du plus actif du plus au moins actif (par moyenne de jour et nombre d'emprunt).
____________________________________________
"""
# range par ordre décroissant, la moyenne des jours de chaque utilisateurs
# "ascending=True" range par ordre croissant, pour décroissant : ascending=False
""" ordre = moyenne_lecteurs.sort_values(ascending=True) 
# affiche les résultats, en ordre
print (ordre)"""


# Relie les 2 tableaux (tableau emprunts aux tableau lecteurs), grace à lecteur_id de emprunts = id de lecteurs)
complet = pd.merge(
    emprunts, lecteurs, 
    left_on="lecteur_id", 
    right_on="id"
   
)
"""
# a) range le tableau en fonction de la moyenne de jour
#  en utilisant la colonne "nom", du tableau complet, je fais la des jours de chaque utilisateurs
moyennes_lecteurs = complet.groupby("nom")["en_jours"].mean()

# range le résulta des moyenne des dates, par ordre décroissant, de chaques lecteurs
ordre_p_date = moyennes_lecteurs.sort_values(ascending=False)
# affiche l'ordre
print (ordre_p_date)
""""

"""
# b) range le tableau en fonction du nombre d'emprunt
# range le résulta du nombre d'emprunts, par ordre décroissant, de chaques lecteurs
ordre_nbr_emprun = nb_emp_elev.sort_values(ascending=False)
# affiche le nombre nombre d'emprunts par ordre décroissant
print (ordre_nbr_emprun)
"""