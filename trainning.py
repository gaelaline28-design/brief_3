import pandas as pd #importe la bibliothèque de pandas (pour utilisée du sql) et je lui donne le allias "pd"

# je créé un tableau "élèves", base de donnée 
eleves = pd.DataFrame({
    "id":[1,2,3],
    "nom": ["Alice", "bob", "Chloe"],
})

# je créé la base de donnée de "notes"
notes = pd.DataFrame({
    "eleves_id": [1, 1, 2, 3, 3, 3],
    "matiere": ["Math", "Français", "Math", "Math", "Français", "SVT"],
    "note" : [15, 12, 8, 18, 14, 10],
    "date_examen" : ["2026-01-17", "2026-01-20", "2026-06-10", "2026-02-01", "2026-02-05", "2026-02-10"],
    "date_correction" : ["2026-01-17", "2026-01-20", None, "2026-02-05", "2026-02-09", "2026-02-10"],
})

                                      # je compte le nombre d'entrées comme count() ferais
# len est l'équivalent du count dans le sql
print (len(eleves)) #j'affiche le nbr de lignes dans le tableau élèves
# __________________________________________________

                                 # compte le nombre d'entrée de la colonne matière
print (len(notes["matiere"])) # ou print (len(notes.matiere))
# ___________________________________________________

"""# trouver la différence de type entre :

print (type(notes)) # dataFrame
print (type(notes["note"])) # série"""
# ___________________________________________________

                                    """ afficher les notes > 12
 filtre = where"""

"""# j'affiche les "note", qui se trouve dans le tableau notes, suppérieure à 12
print (notes[notes["note"]>12]) 
# ne supprime pas les données du tableau "note"
print (notes)"""
# ___________________________________________________

"""join (en sql) : comment faire "join" en python 
afficher les notes et le nom de l'élève à coté
"""
notes_names = notes.merge(
    eleves, # je join le tableau "eleves" au tableau "notes"
    left_on="eleves_id", #grace à la PRIMARY KEY
    right_on="id",  # et la from key
)

# Afficher le nom et les colonnes utiles
# print(notes_names)
# ___________________________________________________

"""comment faire un group by et count (en sql) en python:
combien de notes chaque élèves a t'il 
(le droit de réutiliser la variable notes_names)
"""
# Compter les notes
"""je créé une var(nb_notes_by_student) en groupant le tableau notes_names 
par 'nom' qui compte les 'notes'"""
nb_notes_by_student = notes_names.groupby("nom").size()
print(nb_notes_by_student)
# ___________________________________________________

"""comment faire un group by et avg (en sql) en python:
calculer la moyenne par élèves
groupby / mean
"""
moyenne_elevs = (
    notes_names.groupby("nom") ["note"].mean()
),
print (f"la moyenne de chaque élève : {moyenne_elevs}")

moyenne_mat = (
    notes_names.groupby("matiere") ["note"].mean()
),
print (f"la moyenne de chaque matières : {moyenne_mat}")
# ___________________________________________________

"""comment faire un having (en sql) en python:
quels élève ont eu plus de moyenne sup à 12
"""
# print (moyenne_elevs[moyenne_elevs > 12])
# ___________________________________________________

"""comment faire un order by (en sql) en python:
classer les élève du meilleur au moins bon
sort_values
"""
print (nb_notes_by_student.sort_values(ascending=False))


 