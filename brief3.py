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
# je demande d'afficher le nombre de ligne dans le tableau "lecteurs"
# print (len(lecteurs))

"""
__________________________________________
2/ Combien d'emprunts ont été réalisés en tout ?
____________________________________________
"""
# je demande d'afficher le nombre de ligne dans le tableau "emprunts"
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
# je mets dans la variable nb_emp_elev en groupant par nom le nombre de lignes
nb_emp_elev = emprunts_eleves.groupby("nom").size()

# j'affiche le nombre de ligne
# print(nb_emp_elev)

"""
__________________________________________
4/ Quels lecteurs ont emprunté plus de 3 livres ?
____________________________________________
"""
""" je réccupère le tableau  nb_emp_elev, créé précédemment, 
où je vérifie si le nombre de livre emprunté est supérieur à 3"""
# print (nb_emp_elev[nb_emp_elev>3])

"""
__________________________________________
5/Pour chaque genre, combien d'exemplaires la 
médiathèque possède-t-elle au total ?
____________________________________________
"""
"""je groupe le tableau livres, en fonction du genre, je compte le nombre de livres, 
pour chaques genre, et je le mets dans le tableau 'nb_genre' """
nb_genre = livres.groupby("genre").size()

# je l'affiche
# print(nb_genre)

"""
__________________________________________
6/ Quelle est la durée moyenne d'un emprunt 
(en jours), parmi ceux déjà rendus ?
____________________________________________
"""
# je convertie les dates en format numérique (précédemment ils etaient en char)
emprunts  = pd.read_csv(
    "emprunts.csv", 
    parse_dates=["date_emprunt", "date_retour"]
)



"""jours [["en_jours"]]= emprunts[date_retour] - emprunts[date_emprunt]"""

"""moyenne_emprunts = len(jours)"""

print (emprunts)
