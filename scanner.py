import yara 
import os 
import time
import sys
from colorama import Fore, Style, init

# Initialisation colorama
init(autoreset=True)

def animation_texte(texte, couleur=Fore.WHITE, delai=0.05):
    """Affiche un texte lettre par lettre"""
    for lettre in texte:
        sys.stdout.write(couleur + lettre)
        sys.stdout.flush()
        time.sleep(delai)
    print(Style.RESET_ALL)

# Logo bouclier ASCII (tu peux le modifier comme tu veux)
bouclier = f"""
{Fore.BLUE}      /\\
    .      .        .      .. .  .  .    ..        . 
.                                                .
                                                 .
                        :-                        
.                   .:=*%%*=:..                  .
 .      ......:-==+##%%%%%%%%##+==-:::....        
       .-*+**#%%%%%%%%%%%%%%%%%%%%%%%%%#%=       .
.      .+****#%%%%%#*++*****##%%%%%%%%%%%#.      .
 .     :*****%%%%*=--:-+=+******#%%%%%%%%%:      .
       :****#%%#-.:---++--+++*#*+*#%%%%%%%-      .
.     .-****#%*:---::--=-:---:=*#**#%%%%%%-      .
      .-****##:-===--+==--==+--+*#**#%%%%%-      .
       :****#+:=--=:=+++--+++=:=*##*#%%%%%-     ..
       :+***%=.:::::----::----:-=**+*%%%%#:      .
.      .=***#+:===-:=+++--+++=:=+##*#%%%%*.      .
.       -***##:-===:-+==--==+--++#**#%%%%-       .
.       .=***%*:---:.:---:=--:-=+**#%%%%*.       .
..       :+**#%#-::-::==-:==--=-:+#%%%%#:         
         .:+**#%%*=--::-::-::--=*%%%%#*:         .
.          .=**##%%#*+==--==+*#%%###*=.          
             -+***##%%%%%%%%###****+-            
              .-=+**************+=-.             
.                .-=++******++=-.                
                     .::--::.                    
                                                ..
.                                                .
 .. . .     .  . .     ..      .. . .   . ....  . 

"""

# Animation d'accueil
print(bouclier)
animation_texte("Bonjour je suis CyberConar", Fore.BLUE)
animation_texte("J'ai créé mon scanner de fichiers", Fore.WHITE)
animation_texte("Plus de 62 virus bloquer par mon anti-virus pour une bonne protection", Fore.BLUE)
animation_texte("N'hésite pas à me donner ton retour sur Discord :", Fore.WHITE)
animation_texte("frxon_", Fore.BLUE)
print("\n" + Style.RESET_ALL)
time.sleep(1)  # petite pause avant le programme

try: 
   rules =yara.compile(filepath="regles.yar")
except Exception as e:
    print(f"Erreur lors du chargement des règles YARA : {e}")
    exit()


def scanner_fichier(chemin):
    """Scanne un fichier avec YARA"""
    try:
       matches = rules.match(chemin)
       if matches: 
           print(f"⚠️ [1 ou Plusieur virus detecté] {chemin} - Règles déclenchées : {[m.rule for m in matches]}")
       else:
           print(f"✅ [0 virus detecté] {chemin}")
    except Exception as e:
          print(f"Erreur lors de l'analyse de {chemin} : {e}")


def scanner_dossier(chemin_dossier):
    """Scanne tous les fichier d'un dossier"""
    for root, _, fichiers in os.walk(chemin_dossier):
        for f in fichiers:
             chemin_fichier = os.path.join(root, f)
             scanner_fichier(chemin_fichier)


# --- Programme principal ---
chemin = input("Entrez le chemin du fichier ou dossier à scanner : ")

if os.path.isfile(chemin):
     scanner_fichier(chemin)
elif os.path.isdir(chemin):
     scanner_dossier(chemin)
else:
    print("Chemin invalide. Veuilliez entre un fichier ou un dossier existant.")
input("\nAppuyez sur Entrée pour fermer...")
