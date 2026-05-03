#Exercice 3 : Conversion input
# Demander un âge à l’utilisateur et afficher l’âge + 1 an.
#Exercice 4 : Calcul sommaire
# Demander deux nombres → afficher la somme.
# print("on veut faire la somme de 2 nombres")
# nombre1= float(input("entrez le premier nombre : "))
# print(f" vous avez saisi {nombre1}")
# nombre2= float (input("entrez le premier nombre : "))
# print(f"vous avez saisi {nombre2}")
# add= nombre1 + nombre2
# print (f"la somme de {nombre1} + {nombre2} est égale à {add}")

# Exercice 8 : Moyenne
# Demander 3 notes → calculer la moyenne
 
print("on veut calculer la moyenne de 3 notes")
note1= float(input("saisissez la première note : "))
print(f"vous avez saisi {note1}")
note2= float(input("saisissez la seconde note : "))
print(f"vous avez saisi {note2}")
note3= float(input("saisissez la troisième note : "))
total= note1 + note2 + note3
moyenne= total / 3
arrondir=round(moyenne,2)
print(f"la moyenne de ces trois notes est égale à {arrondir}")