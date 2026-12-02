Clément ALEXANDRE
Naël Ben Hamida--Pharabot

# Introduction
Dans ce projet, nous allons créer un environnement d'apprentissage par renforcement pour un agent ou plusieurs agents d'Intelligence Artificielle. Nous simulerons une grille 2D finie où un drone pourra évoluer "librement". Le drone sera soumis à quelques règles, d'où l'entrainement d'une IA nécessaire. Nous coderons cet environnement en **Python** en groupe. Il y aura 3 modes d'utilisation : Interactif, Automatique ou Exhaustif. 
En terme de programmation objet, nous avons seulement écrit la classe Environnement. 

# Règles & environnement 

Le drone disposera d’une autonomie limitée, devra éviter des obstacles, revenir
se recharger lorsque nécessaire, et cherchera à maximiser la couverture de zones de patrouille sans se crasher. 

Il y aura aussi 3 types de zones différentes sur notre grille 2D :La Base du drone, les zones Safes et les zones Dangereuses. 
Le drone décollera d'une base (une case) et pourra aussi s'y poser pour se recharger. 

# Implémentation

Le code est divisé dans 2 fichiers : Main.py et environnement.py.
Main permet de lancer le projet, et contient les fonctions pour lancer les différents modes, dont l'interface utilisateur. 
Environnement contient toutes les fonctions pour les actions du drone, et l'affichage terminal. 

Nous avons importer csv et os, pour le mode automatique.
# Modes d'utilisation
Il existe 3 modes possibles. Pour choisir il suffit d'appuyer sur le chiffre correspondant quand demandé.
### Mode Interactif
Ce mode laisse l'utilisateur choisir son parcours. Il permet de choisir entre les 8 actions possibles : take off, move step, avoid maneuver, home, dock, undock, charge et emergency stop. 
Si l'utilisateur choisit une action impossibledonc que les préconditions ne sont pas rempli, un message d'erreur avertit l'utilisateur et le laisse rechoisir. 

Move step et avoid maneuver affiche en plus, si sélectionné, la liste des choix possibles en plus avec les coordonnées et si la case est un danger ou non. Rien n'empêche d'aller sur une case danger. Il ne reste plus qu'à entrer dans la console le choix de directions. *Donc pas de Random.*
On peut aussi quitter le mode si besoin. Cela ne reset pas la partie.
### Mode Automatique
Ce mode permet de passer des actions en avance. On peut choisir de donner un fichier CSV en paramètre, ou on peut écrire directement les différentes actions à effectuer dans le code. 

Dans le fichier CSV il faut écrire le nom complet des actions ( ex : takeoff_cmd, move_step, avoid_maneuver...). 
Si le drone se crash, on quitte la simulation. 

Pour fonctionner, le mode automatique cherche d'abord le fichier CSV si un filepath a été spécifié lors su choix du mode automatique grâce à un input. Si rien n'est spécifié on lance un fichier test. 
Si le fichier n'est pas trouvé un erreur se lance mais on revient à la page de choix des modes. 

Il y aura ensuite écrit dans le terminal le résultat de toutes ces actions. 
Ce mode est très similaire au mode interactif mais les choix sont déjà programmés. 
### Mode Exhaustif
Ce mode est de loin le plus complexe du projet. 

Son objectif est de cartographier de manière rigoureuse l'espace des états atteignables depuis une configuration initiale. Il simule, pour chaque état du drone, toutes les actions possibles du drone et permet donc de s'assurer que toutes les mécaniques de l'environnement (déplacement, charge etc...) respectent bien les contraintes du projet. 

On test donc chaque action possible, et on crée une branche par action, puis on réessaye toutes les actions possibles et on recrée une branche par action, et ainsi de suite. 
Heureusement, nous avons créée max_depth n, qui stop la création de branches si on est à la n-ième génération. Donc on test n actions consécutives. 

L'exploration s'appuie sur un algorithme de parcours en largeur (BFS)
L'algorithme gère le non-déterminisme : si une action peut avoir plusieurs issues différentes, l'environnement est cloné pour explorer chaque branches. Pour éviter les boucles infinies, chaque configuration est condensée en une empreinte unique,le hachage, regroupant les variables (position, batterie, zones explorées...), permettant à l'algorithme de ne jamais analyser deux fois la même situation et donc d'économiser énormément de mémoire active. 

Enfin, notre code génère le graphe de transition des états. Il est possible de le voir dans le terminal en décommettant la ligne print(graph) dans le main de Main.py. 

Lorsque l'on lance le mode exhaustif, le processeur calcul et le terminal renvoie le nombre total d'états et le nombre d'états où le drone s'est crashé. 

De base, le mode exhaustif test une taille de grille 6x6 avec une max_depth de 1000. Il faut modifier dans le code pour pouvoir changer. 

# Partie Graphique
Notre environnement possède une partie graphique très simple qui affiche la grille complète dans le terminal. Nous avons fait en sorte qu'elle soit le plus clair possible. On peut voir la base du drone, la position actuelle du drone, les cases safes non explorées, les cases safes déjà explorées et les cases Danger. 
Nous avons aussi mis une légende pour que tout soit le plus compréhensible possible. 
La fonction render dans environnement.py s'occupe de tout. 

# Difficultés Rencontrées

### Compréhension du projet
Une partie du travail qui nous a posé problème a été de comprendre réellement ce qui été attendu du projet. Les consignes étaient claires, mais beaucoup de petites subtilités été sujets à discussion. Notamment la gestion de la récompense, que nous pensions nécessaires ne l'étaient en fait pas. 
Puis le mode Automatique et surtout le mode Exhaustif ont été difficile à interpréter. Si le mode Automatique n'était en réalité pas si difficile, il suffisait de s'occuper de lire les actions dans un fichier CSV. Cependant le mode Exhaustif a nécessité quelques recherches et à été quelques peu long à coder. 

### Erreurs de codage
Certaines parties nous ont particulièrement retardé. Par exemple la partie graphique ne vouait pas se réactualiser correctement, notamment à cause de variables d'états qui ne se réactualiser pas au bon moment, ou le code couleur qui demandé finalement des commandes poussées en Python que nous avions oublié. 

### Mode exhaustif 
Ce mode a été très long à comprendre, coder et interpréter les résultats. En effet il est difficile de visualiser le résultat attendu de ce mode. Ce n'est qu'en comparant avec nos camarades de classes que l'on a pu comprendre la direction dans laquelle nous devions avancer. Notamment la fonction get_all_successors() a été longue à écrire pour gérer le non-déterminisme. 

# Informations d'utilisation

Pour les utilisateurs : Voir le [[AI/Projet1/Manuel d'Utilisation Utilisateur|Manuel d'Utilisation Utilisateur]]

Pour les développeurs : Voir le [[Manuel d'Utilisation Développeur]]

# Conclusion

Ce projet était intéressant pour comprendre le fonctionnement d'un environnement d'apprentissage d'agent IA.
