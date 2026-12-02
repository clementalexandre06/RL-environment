Clément ALEXANDRE
Naël Ben Hamida--Pharabot

# Choisir le mode d'Utilisation
```
Choose a mode:
1. Interactive Mode
2. Automatic Mode
3. Exhaustive Mode

0 .Exit Program
```
Il suffit de cliquer sur la touche correspondante au mode voulue lorsque ce message apparaît dans le terminal après avoir lancé le programme. 

_Exemple : Enter your choice: 1_  -> lance le mode interactif 

Cliquez sur Entrée pour valider. 
Pour quitter il suffit de cliquer sur 0. 

# Mode interactif
Voir le [[AI/Projet1/Manuel d'Utilisation Utilisateur|Manuel d'Utilisation Utilisateur]].

# Mode automatique
Pour utiliser ce mode, il faut écrire et mettre un ficher CSV en paramètre. 
Cela se fait au moment du choix du mode Automatique. Un Input laissera l'utilisateur choisir entre appuyer sur Entrée pour prendre le fichier de test classique déjà présent, ou écrire directement le chemin vers le fichier CSV voulu. Si le chemin n'est pas reconnu, une erreur s'affichera dans le terminal et l'utilisateur pourra réessayer. 

Pour le fichier CSV, chaque action doit être écrite parfaitement, sinon il y aura une erreur et la commande sera ignoré. Les commandes possibles sont : 
- takeoff_cmd
- move_step
- avoid_maneuver
- return_home
- dock_cmd
- undock_cmd
- charge_step
- emergency_stop

Ce mode va lire les actions du fichier et les effectuer à la suite. Le terminal va afficher le résultat final, avec les cases et zones explorées et l'état du drone. 

# Mode exhaustif
Ce mode test toutes les combinaisons possibles de manière intelligentes (sans refaire plusieurs fois les mêmes actions si l'on connait déjà le résultat) avec un système de branches et de parcours en largeur. 
Ce mode sert surtout à vérifier que chaque état est atteignable et que l'environnement est fonctionnel. 
De base, le mode exhaustif test une taille de grille 6x6 avec une max_depth de 1000. Il faut modifier dans le code pour pouvoir changer. 




