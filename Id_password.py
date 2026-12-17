#!/usr/bin/env python3 


from pathlib import Path
from STYLE import style
import secrets
import hashlib

def hashe(mot: str) -> str:

        if not isinstance(mot , str ):

                raise TypeError("Veuillez entrer uniquement des chaines de caractere svp !")

        return hashlib.sha256(mot.encode('utf-8' , errors="ignore")).hexdigest()

def cookie(numero: int = 15) -> str:
 
        if not isinstance(numero , int):

                raise TypeError("Veuillez entrer un nombre svp !")

        if numero <=0 :

                raise ValueError("Uniquement des valeurs positives !")

        return secrets.token_hex(numero)

def identification() -> str|None:

    chemin = Path("/home/nathan/Bureau/python/identification_mot_de_passe/nom_pass.txt").expanduser()
    
    try:
            
        nom = input("Entrer votre nom ici: ").lower().strip()

        mot_pass = input("Ton mot de passe: ").strip()
    
    except KeyboardInterrupt:

        return None

    if not nom:

        print ("Aucun nom n'a été entré")

        return None

    if not mot_pass:

        print ("Entrer votre mot de passe !")

        return None

    try :

        with open(chemin , "r" , encoding='utf-8' , errors="ignore") as fichier:
                
            for ligne in fichier:
                        
                mots_ligne = ligne.split()
                        
                if len(mots_ligne) >= 3 :

                    if secrets.compare_digest(nom , mots_ligne[0]) and secrets.compare_digest(hashe(mot_pass) , mots_ligne[2]):

                        print (f"Bienvenue Mr.{style(nom.capitalize() , "JAUNE")}, voici votre cookie d'authentification [ {style(cookie(), "ROUGE")} ], RETENEZ-LE !!!")

                        return True

                    else :

                        continue

            print("Nom ou mot de passe incorrect")

    except FileNotFoundError :

            print ("Le fichier pour l'authentification n'existe pas ou est corrompu !")

            return None

if __name__ == "__main__" :
    
    identification()
