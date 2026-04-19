
"""description   (avec le djais ou 3 guillemets on fais des commentaire


"""
nom =input("quel est votre nom ?")
age= input("quel est votre age ?")

try:
    age_prochain = int(age) + 1
except:
    print("ERREUR: vous devez inserer un nommbre pour l'age .")
else:
    print("vous vous appellez " + nom + " ,vous avez " + age + "ans .")
    print("l'an prochain vous aurez " + str(age_prochain ) + " ans .")









