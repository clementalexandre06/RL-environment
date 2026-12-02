import csv
import os

import environment

def get_hashable_state(env):
    """Retourne une représentation immuable de l'état pour vérifier les doublons."""
    return (env.posX, env.posY, env.battery, env.obstacle_distance, 
            env.docked, env.airborne, env.crashed, frozenset(env.visZones))

def interactive_mode(env):
    while True:
        print("\n" + "-"*30)
        print("Choose an action:")
        print("1. Takeoff")
        print("2. Move Step")
        print("3. Avoid Maneuver")
        print("4. Return Home")
        print("5. Dock")
        print("6. Undock")
        print("7. Charge")
        print("8. Emergency Stop")
        print("0. Exit Interactive Mode")
        
        choice = input("Enter your choice: ")
        env.render()
        
        if choice == '1': 
            env.takeoff_cmd()
            
        elif choice == '2':
            choices = env.get_move_step_choices()
            if not choices:
                env.move_step() # Va juste déclencher l'affichage de l'erreur des préconditions
            else:
                print("\nAvailable directions:")
                for i, (nx, ny) in enumerate(choices):
                    status = " DANGER" if (nx, ny) in env.danger else " Safe"
                    print(f"  {i+1}. Go to ({nx}, {ny}) - {status}")
                try:
                    move_idx = int(input("Select destination (or 0 to cancel): ")) - 1
                    if move_idx == -1: continue
                    if 0 <= move_idx < len(choices):
                        env.move_step(choices[move_idx])
                    else:
                        print("Invalid selection.")
                except ValueError:
                    print("Invalid input.")
                    
        elif choice == '3':
            choices = env.get_avoid_maneuver_choices()
            if not choices:
                env.avoid_maneuver()
            else:
                print("\nAvailable safe directions (or all if none safe):")
                for i, (nx, ny) in enumerate(choices):
                    status = " DANGER" if (nx, ny) in env.danger else " Safe"
                    print(f"  {i+1}. Go to ({nx}, {ny}) - {status}")
                try:
                    move_idx = int(input("Select destination (or 0 to cancel): ")) - 1
                    if move_idx == -1: continue
                    if 0 <= move_idx < len(choices):
                        env.avoid_maneuver(choices[move_idx])
                    else:
                        print("Invalid selection.")
                except ValueError:
                    print("Invalid input.")
                    
        elif choice == '4': env.return_home()
        elif choice == '5': env.dock_cmd()
        elif choice == '6': env.undock_cmd()
        elif choice == '7': env.charge_step()
        elif choice == '8': env.emergency_stop()
        elif choice == '0': break
        else: print("Invalid choice, please try again.")
        
        print("\nCurrent State:")
        print(env.get_state())

def automatic_mode(env, actions):
    """
    Exécute une liste d'actions. 
    Supporte les formats :
    - "takeoff_cmd"
    - ("move_step", "N")  <-- Nouveau format avec direction
    """
    for item in actions:
        # Gestion du format : soit une string simple, soit un tuple (action, direction)
        if isinstance(item, tuple):
            action = item[0]
            direction = item[1]
        else:
            action = item
            direction = None

        print(f"\n--- Executing: {action} {'(' + direction + ')' if direction else ''} ---")
        
        if action == 'takeoff_cmd': 
            env.takeoff_cmd()
        elif action == 'move_step':
            # On traduit la direction (N,S,E,W) en coordonnées via la fonction utilitaire
            target = env.get_coords_from_direction(direction) if direction else None
            env.move_step(target)
        elif action == 'avoid_maneuver':
            target = env.get_coords_from_direction(direction) if direction else None
            env.avoid_maneuver(target)
        elif action == 'return_home': 
            env.return_home()
        elif action == 'dock_cmd': 
            env.dock_cmd()
        elif action == 'undock_cmd': 
            env.undock_cmd()
        elif action == 'charge_step': 
            env.charge_step()
        elif action == 'emergency_stop': 
            env.emergency_stop()
        else: 
            print(f"Invalid action: {action}, stopping process.")
            break
        
        print(env.get_state())
        if env.crashed == 1:
            print("Drone has crashed. Exiting automatic mode.")
            break

def exhaustive_mode(env, max_depth=4):
    print(f"\nStarting Exhaustive Exploration (Max Depth: {max_depth})...")
    graph = {}
    initial_hash = get_hashable_state(env)
    
    queue = [(env, 0,initial_hash)]
    

    graph[initial_hash] = {
        'depth': 0,
        'crashed': env.crashed == 1,
        'transitions': [] # Liste des hash des états suivants
    }
    
    total_states = 1
    crashes = 0
    
    while queue:
        current_env, depth, current_hash = queue.pop(0)
        total_states += 1
        
        if current_env.crashed == 1:
            crashes += 1
            
        if depth >= max_depth:
            continue
            
        successors = current_env.get_all_successors()

        for succ in successors:
            state_hash = get_hashable_state(succ)
            graph[current_hash]['transitions'].append(state_hash)

            if state_hash not in graph:
                graph[state_hash] = {
                    'depth': depth + 1,
                    'crashed': succ.crashed == 1,
                    'transitions': []
                }
                total_states += 1
                queue.append((succ, depth + 1, state_hash))
                
    print("\n--- Exploration Summary ---")
    print(f"Total unique states visited: {total_states}")
    print(f"Total crash states reached: {crashes}")
    print("---------------------------")
    return graph

def load_actions_from_csv(filepath):
    actions_list = []
    if not os.path.exists(filepath):
        print(f"Erreur : Le fichier '{filepath}' est introuvable.")
        return []

    try:
        with open(filepath, mode='r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                if not row or row[0].lower() in ['action', 'actions']:
                    continue
                
                action = row[0].strip()
                # On récupère la direction si elle existe en colonne 2
                direction = row[1].strip().upper() if len(row) > 1 else None
                
                if action:
                    # On stocke sous forme de tuple pour automatic_mode
                    actions_list.append((action, direction))
                    
        return actions_list
    except Exception as e:
        print(f"Erreur : {e}")
        return []

def main():
    # Coordonnées (0,0) par défaut et base en (0,0) pour respecter l'initialisation du document B
    env = environment.Environment(maxX=5, maxY=5, zoneCount=4, baseX=0, baseY=0)
    
    while True:
        print("\n=== DRONE RL ENVIRONMENT ===")
        print("Choose a mode:")
        print("1. Interactive Mode")
        print("2. Automatic Mode")
        print("3. Exhaustive Mode")
        print("0. Exit Program")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            interactive_mode(env)
        elif choice == '2':
            # Demander le fichier à l'utilisateur
            filepath = input("Entrez le nom du fichier CSV (ou appuyez sur Entrée pour 'test_scenario.csv') : ")
            if not filepath:
                filepath = "test_scenario.csv"
                
            # Charger les actions
            actions = load_actions_from_csv(filepath)
            
            if actions:
                # On initialise un environnement propre pour le test
                test_env = environment.Environment(maxX=5, maxY=5, zoneCount=4, baseX=0, baseY=0)
                automatic_mode(test_env, actions)
            else:
                print("Simulation annulée : aucune action à exécuter.")
        elif choice == '3':
            

            test_env = environment.Environment(maxX=5, maxY=5, zoneCount=4, baseX=0, baseY=0)

            graph = exhaustive_mode(test_env, max_depth=1000)
            
            #Décommenter le print ci dessous pour visualiser le graphe de transistion.

            #print(graph)

        elif choice == '0':
            print("Goodbye!")
            break
        elif choice == '0': break
        else:
            print("Invalid choice, please try again.")
        
        # print("\nCurrent State:")
        # print(env.get_state())
        
        
        

if __name__ == "__main__":
    main()