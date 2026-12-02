Clément ALEXANDRE
Naël Ben Hamida--Pharabot


Voici le manuel d'utilisation d’utilisateur.
A utiliser pour le mode Interactif

# Choisir le mode interactif
```=== DRONE RL ENVIRONMENT ===
Choose a mode:
1. Interactive Mode
2. Automatic Mode
3. Exhaustive Mode

0 .Exit Program
```
Il suffit de cliquer sur la touche 1 quand ce message apparaît dans le terminal après avoir lancé le programme. 

_Enter your choice: 1_ 

Cliquez sur Entrée pour valider. 
Pour quitter il suffit de cliquer sur 0. 
Pour les autres modes voir le [[Manuel d'Utilisation Développeur]]. 
# Commandes de base

Lorsque le message "Choose an action:" (choisissez une action) apparait dans le terminal, plusieurs choix s'offrent à vous :

- "1. Takeoff" (Décollage) -> Cela sert à faire décoller le drone de sa base. Ne fonctionne que si le drone est sur la case de sa base, ne vole pas et est "docked" (voir n°5). 

- "2. Move Step" -> (Se déplacer d'une case) -> Cela sert à déplacer le drone d'une case. Utiliser cette option va consommer 1 de batterie et va forcément faire déplacer le drone dans une nouvelle case. Lorsque cette option est sélectionnée, toutes les options de déplacement vont s'afficher dans le terminal : 

	"Available directions: " (directions possibles) :
	
	- 4 ou moins options s'offrent à vous, selon la position du drone (on ne peut pas sortir de la grille). Les chiffres qui s'affichent sont les coordonnées valides de déplacement. On ne peut pas rester sur place. A côté de chaque option de déplacement est indiqué si la case est Safe (sûr) ou Danger (dangereuse). 
	
	- Select destination (or 0 to cancel): (Sélectionner une destination (ou 0 pour annuler)) 
		Il suffit de marquer le numéro correspondant à la destination choisie, ou 0 pour revenir en arrière dans les choix d'options. 
		
	Après avoir choisi, le plan va s'afficher et indiquer l'état du drone. 

- "3. Avoid Maneuver" (manœuvre d'évitement) -> Cette option sert à éviter une case danger en urgence. Elle consomme 2 de batterie. Elle propose uniquement les options Safe de chaque déplacement ! Si aucune case n'est Safe, alors les proposent toutes. Fonctionne de manière similaire a l'option précédente. 

- "4. Return Home" (Retour à la maison) -> Cela sert à faire revenir le drone vers sa base. C'est un déplacement de 1 case automatique vers la base la plus proche. Cela consomme aussi 1 de batterie. Sa seule utilité est de retourner le plus rapidement possible vers sa base sans réfléchir. 

- "5. Dock" (Amarrer) -> Cela sert à faire atterir le drone à sa base. Ne fonctionne que si le drone est au dessus de sa base.

- "6. Undock" (se détacher) -> Cela sert à se préparer à décoller de sa base. Purement role-play. Il faut décoller si on veut faire déplacer le drone. Cela ne consomme pas de batterie. 

- "7. Charge" (Charger) -> Cela fait recharger les batteries du drone de 5 en 5 jusqu'à 100. Ne fonctionne que si le drone est amarrer à sa base.

- "8. Emergency Stop" (Arrêt d'urgence) -> Cela sert à faire arrêter le drone en urgence. Compte comme si le drone s'est crashé. 

- "0. Exit Interactive Mode" (Sortir du mode interactif) -> Pour quitter le mode interactif. Cela ne va pas réinitialiser la partie. 


Après avoir bien réfléchie, il faudra appuyer sur la touche correspondante au numéro de l'action comme l'indique le message attendant l'input :  "Enter your choice: " (Entrez votre choix). Il suffit alors d'appuyer sur la touche $Entrée$.

Exemple : Je suis en vol, je veux faire déplacer rentrer le drone à sa base. J'appuie donc sur 4 :
"Enter your choice: 4" et je valide. Le drone va se déplacer vers sa base et consommer 1 de batterie. 

Le terminal affichera la position du drone, de sa base, celle des cases explorées ou non et les cases danger. 

Si le drone se crash e jeu se termine.
