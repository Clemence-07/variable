# #ceci est un code

# nom = "eren" 
# age = 15
# taille = 150.6
# is_student = False

# # affichage des données


# #affichage des données sur une meme ligne avec formatages
# print("je vais affichae les données sur une ligne")

# print(f"je m'appelle {nom} , j'ai {age} ans , je mesure {taille} cm , je suis etudiante ? {is_student}" )

#exercice 3 : conversion input
"""demander un âge à l'utilisateur et affiche l'âge + 1 ans"""

age = int(input(f"enter your age : ")) 
print(f"you have entered : {age} years")
age2 = age + 1
print(f"next year you will have {age2} years")

 # exercice 4 : 
"""demander deux nombres->afficher la somme"""

print("on veut faire la somme de deux nombres" )
nomber1 = float(input("tapez le premier nombre : "))
print(f"vous avez tapez {nomber1}")
nomber2 = float(input("tapez le second nombre : "))
print(f"vous avez tapez {nomber2}")
somme = nomber1 + nomber2
print(f"soit {nomber1} et {nomber2} la somme est égale à {somme} ")

# exercice 5 : 
"""demander la longeur du côté -> afficher l'aire"""

longueur = float(input(f"entrez la longeur d'un côté du carée en mettre : " ))
print(f"vous avez saisi {longueur} m")
aire = longueur * longueur
print(f"l'aire du carée est donc : {aire} m²")

# exercice 6 : 
"""demander un nombre de minutes -> convertir en heures (+minutes restantes)."""

print("on cherche à convertir les minutes en heures")
minute =float(input("veuillez entrez un nombre de minutes : "))
print(f"vous avez tapez : {minute} min")              
convertion = minute / 60
print(f"{minute} minutes équivaut à {convertion} heures")

# exercice 7 :
"""demander salaire mensuel -> afficher le salaire annuel."""

print("on veut trouvez votre salaire annuel en dollars.")
mensuel = float(input(f"quel est votre salaire mensuel? : "))
print(f"vous avez saisi {mensuel}$")
annuel = mensuel * 12
print(f"votre salaire annuel est : {annuel}$")
 
# exercice 8 :
"""demander 3 notes -> calculer la moyenne.""" 

print("on veut calculer la moyenne de 3 notes")
note1 = float(input("entrez la premiére note : "))
print(f"vous avez saisi {note1}")
note2 = float(input("entrez la deuxième note : "))
print(f"vous avez saisi {note2}")
note3 = float(input("entrez le troisième nombre : "))
total = note1 + note2 + note3
moyenne= total / 3
print(f"la moyenne de ces notes est {moyenne}")

# exercice 9 :
"""Distance (km) + durée (h) -> vitesse moyenne."""

print("on veut calculer la vitesse moyenne d'une distance par rapport au temps")
distance= float(input("entrez une distance en km :"))
print(f"vous avez taper {distance} km")
durée= float(input("entrez une durée en heure : "))
print(f"vous avez taper {durée} h")
vitesse= distance / durée
print(f"la vitesse moyenne est égale à {vitesse} km/h")

# exercice 10 :
"""demander 2 nombres, puis afficher : """
 
print("on a besoin de 2 nombres pour effectuer des opération")
first= float(input("entrez le premier nombre : "))
print(f"vous avez saisi {first}")
second=float(input("entrez le deuxième nombre : "))
print(f"vous avez saisi {second}")
addition= first + second
print(f"{first} + {second} = {addition}")
soustration= first - second
print(f"{first} - {second} = {soustration}")