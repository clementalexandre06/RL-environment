import random
import copy

class Environment:
    def __init__(self, maxX=10, maxY=10, zoneCount=4, baseX=0, baseY=0):
        self.maxX = maxX
        self.maxY = maxY
        self.zoneCount = zoneCount
        self.baseX = baseX
        self.baseY = baseY
        

        # Initialisation selon la spécification
        self.posX = 0
        self.posY = 0
        self.battery = 100
        self.obstacle_distance = 2
        self.docked = 0
        self.airborne = 0
        self.crashed = 0
        
        # Danger doit être un set de tuples (x, y)
        self.danger = self.generate_danger_cells(5) 
        self.visZones = {self.get_zone(self.posX, self.posY)}
        # affichage
        self.visited_cells = {(self.posX, self.posY)}

    def get_zone(self, x, y):
        midX = self.maxX // 2
        midY = self.maxY // 2
        if x <= midX and y <= midY:
            return 1
        elif x <= midX and y > midY:
            return 2
        elif x > midX and y <= midY:
            return 3
        else:
            return 4

    def generate_danger_cells(self, num_cells):
        danger = set()
        # On s'assure que la base n'est pas une zone dangereuse pour éviter un crash au démarrage
        while len(danger) < num_cells:
            x = random.randint(0, self.maxX)
            y = random.randint(0, self.maxY)
            if (x, y) != (self.baseX, self.baseY):
                danger.add((x, y))
        return danger

    def check_invariant(self):
        assert 0 <= self.posX <= self.maxX, f"posX out of bounds: {self.posX}"
        assert 0 <= self.posY <= self.maxY, f"posY out of bounds: {self.posY}"
        assert 0 <= self.battery <= 100, f"Battery level out of bounds: {self.battery}"
        assert self.obstacle_distance >= 0, f"obstacle_distance negative: {self.obstacle_distance}"
        assert self.docked in (0, 1), f"docked not boolean: {self.docked}"
        assert self.airborne in (0, 1), f"airborne not boolean: {self.airborne}"
        assert self.crashed in (0, 1), f"crashed not boolean: {self.crashed}"
        
        if self.crashed == 1 or self.docked == 1:
            assert self.airborne == 0, "Invariant crashed/airborne/docked failed"
            
        if self.docked == 1:
            assert self.posX == self.baseX and self.posY == self.baseY, "Invariant docked/baseXY failed"
            
        assert self.visZones.issubset(set(range(1, self.zoneCount + 1))), f"visZones out of range: {self.visZones}"

    def get_state(self):
        return {
            "posX": self.posX, "posY": self.posY,
            "battery": self.battery, "obstacle_distance": self.obstacle_distance,
            "docked": self.docked, "airborne": self.airborne, "crashed": self.crashed,
            "visZones": set(self.visZones)
        }

    # --- OPERATIONS POUR MODES INTERACTIF ET AUTOMATIQUE ---
    
    def takeoff_cmd(self):
        if self.crashed == 0 and self.airborne == 0 and self.docked == 0 and self.battery > 0:
            self.airborne = 1
            if (self.posX, self.posY) in self.danger:
                self.obstacle_distance = 0
            else:
                self.obstacle_distance = 2
            self.check_invariant()
            print("Takeoff successful.")
            return True
        print("Cannot takeoff: preconditions not met.")
        return False

    def get_move_step_choices(self):
            """Retourne la liste des cases accessibles pour un move_step."""
            if not (self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 0):
                return []
            potential_moves = [(self.posX, self.posY+1), (self.posX, self.posY-1), (self.posX+1, self.posY), (self.posX-1, self.posY)]
            return [m for m in potential_moves if 0 <= m[0] <= self.maxX and 0 <= m[1] <= self.maxY]

    def get_avoid_maneuver_choices(self):
        """Retourne la liste des cases accessibles pour un avoid_maneuver.
        Dans le cas favorable (au moins un voisin sûr), retourne uniquement les voisins sûrs.
        Sinon, retourne tous les voisins accessibles."""
        if not (self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 1):
            return []
        potential_moves = [(self.posX, self.posY+1), (self.posX, self.posY-1), (self.posX+1, self.posY), (self.posX-1, self.posY)]
        realistic_moves = [m for m in potential_moves if 0 <= m[0] <= self.maxX and 0 <= m[1] <= self.maxY]
        safe_moves = [m for m in realistic_moves if m not in self.danger]
        
        # S'il y a des cases sûres, on ne propose que celles-là. Sinon, on propose toutes les cases accessibles.
        return safe_moves if safe_moves else realistic_moves

    # --- Actions mises à jour avec paramètre optionnel ---

    def move_step(self, chosen_move=None):
        choices = self.get_move_step_choices()
        if not choices:
            print("Cannot move: preconditions not met.")
            return False
            
        # Si un choix valide est passé en paramètre, on l'utilise, sinon on tire au hasard
        if chosen_move and chosen_move in choices:
            nextX, nextY = chosen_move
        else:
            nextX, nextY = random.choice(choices)
            
        self.posX, self.posY = nextX, nextY
        self.battery -= 1
        self.visZones.add(self.get_zone(self.posX, self.posY))
        #affichage
        self.visited_cells.add((self.posX, self.posY))
        self.obstacle_distance = 0 if (nextX, nextY) in self.danger else 2
        self.check_invariant()
        print(f"Moved drone to ({self.posX}, {self.posY}).")
        return True

    def avoid_maneuver(self, chosen_move=None):
        # Préconditions
        if not (self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 1):
            print("Cannot avoid maneuver: preconditions not met.")
            return False
        
        # Calculer tous les voisins atteignables
        potential_moves = [
            (self.posX, self.posY+1), (self.posX, self.posY-1),
            (self.posX+1, self.posY), (self.posX-1, self.posY)
        ]
        realistic_moves = [
            m for m in potential_moves 
            if 0 <= m[0] <= self.maxX and 0 <= m[1] <= self.maxY
        ]
        
        # Vérifier s'il existe au moins un voisin non dangereux
        safe_moves = [m for m in realistic_moves if m not in self.danger]
        has_safe_neighbor = len(safe_moves) > 0
        
        if has_safe_neighbor:
            # Cas favorable : choisir une cellule non dangereuse
            if chosen_move and chosen_move in safe_moves:
                nextX, nextY = chosen_move
            else:
                nextX, nextY = random.choice(safe_moves)
                
            self.posX, self.posY = nextX, nextY
            self.battery -= 2
            self.visZones.add(self.get_zone(self.posX, self.posY))
            self.visited_cells.add((self.posX, self.posY))
            self.obstacle_distance = 2  # Toujours 2 dans le cas favorable
            
        else:
            # Cas défavorable : choisir n'importe quelle cellule voisine
            if chosen_move and chosen_move in realistic_moves:
                nextX, nextY = chosen_move
            else:
                nextX, nextY = random.choice(realistic_moves)
                
            self.posX, self.posY = nextX, nextY
            self.battery -= 2
            self.visZones.add(self.get_zone(self.posX, self.posY))
            self.visited_cells.add((self.posX, self.posY))
            
            # Mise à jour conditionnelle de obstacle_distance
            if (nextX, nextY) in self.danger:
                self.obstacle_distance = 0
            else:
                self.obstacle_distance = 2
        
        self.check_invariant()
        print(f"Avoid maneuver to ({self.posX}, {self.posY}).")
        return True

    def return_home(self):
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 0:
            nextX = self.posX + 1 if self.posX < self.baseX else (self.posX - 1 if self.posX > self.baseX else self.posX)
            nextY = self.posY + 1 if self.posY < self.baseY else (self.posY - 1 if self.posY > self.baseY else self.posY)
            
            self.posX, self.posY = nextX, nextY
            self.battery -= 1
            self.visZones.add(self.get_zone(self.posX, self.posY))
            #affichage
            self.visited_cells.add((self.posX, self.posY))

            self.obstacle_distance = 0 if (nextX, nextY) in self.danger else 2
            self.check_invariant()
            print(f"Returned home to ({self.posX}, {self.posY}).")
            return True
        print("Cannot return home: preconditions not met.")
        return False

    def dock_cmd(self):
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.posX == self.baseX and self.posY == self.baseY:
            self.docked = 1
            self.airborne = 0
            self.check_invariant()
            print("Docked successfully.")
            return True
        print("Cannot dock: preconditions not met.")
        return False

    def undock_cmd(self):
        if self.crashed == 0 and self.docked == 1 and self.battery > 0:
            self.docked = 0
            self.airborne = 1
            self.visZones.add(self.get_zone(self.baseX, self.baseY))
            self.check_invariant()
            print("Undocked successfully.")
            return True
        print("Cannot undock: preconditions not met.")
        return False

    def charge_step(self):
        if self.crashed == 0 and self.docked == 1:
            self.battery = min(100, self.battery + 5)
            self.check_invariant()
            print("Charging step complete.")
            return True
        print("Cannot charge: preconditions not met.")
        return False

    def emergency_stop(self):
        self.crashed = 1
        self.airborne = 0
        self.docked = 0
        self.obstacle_distance = 0
        self.check_invariant()
        print("Emergency stop triggered.")
        return True

    # --- EXPLORATION EXHAUSTIVE ---
    
    def clone(self):
        return copy.deepcopy(self)

    def get_all_successors(self):
        """Génère tous les états successeurs possibles (toutes actions x toutes directions)."""
        successors = []
        
        # 1. TAKEOFF
        if self.crashed == 0 and self.airborne == 0 and self.docked == 0 and self.battery > 0:
            env = self.clone()
            env.airborne = 1
            env.obstacle_distance = 0 if (env.posX, env.posY) in env.danger else 2
            successors.append(env)

        # 2. MOVE STEP (Non-déterminisme : 4 directions possibles)
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 0:
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nx, ny = self.posX + dx, self.posY + dy
                if 0 <= nx <= self.maxX and 0 <= ny <= self.maxY:
                    env = self.clone()
                    env.posX, env.posY = nx, ny
                    env.battery -= 1
                    env.visZones.add(env.get_zone(nx, ny))
                    env.visited_cells.add((nx, ny))
                    env.obstacle_distance = 0 if (nx, ny) in env.danger else 2
                    successors.append(env)

        # 3. AVOID MANEUVER (Non-déterminisme avec logique SELECT)
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 1:
            moves = [(self.posX+dx, self.posY+dy) for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]]
            realistic_moves = [m for m in moves if 0 <= m[0] <= self.maxX and 0 <= m[1] <= self.maxY]
            safe_moves = [m for m in realistic_moves if m not in self.danger]
            
            has_safe_neighbor = len(safe_moves) > 0
            
            if has_safe_neighbor:
                # Cas favorable : on choisit parmi les voisins sûrs
                for nx, ny in safe_moves:
                    env = self.clone()
                    env.posX, env.posY = nx, ny
                    env.battery -= 2
                    env.visZones.add(env.get_zone(nx, ny))
                    env.visited_cells.add((nx, ny))
                    env.obstacle_distance = 2  # Toujours 2 dans le cas favorable
                    successors.append(env)
            else:
                # Cas défavorable : on choisit parmi tous les voisins
                for nx, ny in realistic_moves:
                    env = self.clone()
                    env.posX, env.posY = nx, ny
                    env.battery -= 2
                    env.visZones.add(env.get_zone(nx, ny))
                    env.visited_cells.add((nx, ny))
                    # Mise à jour conditionnelle
                    if (nx, ny) in env.danger:
                        env.obstacle_distance = 0
                    else:
                        env.obstacle_distance = 2
                    successors.append(env)

        # 4. RETURN HOME
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.battery > 0:
            nx = self.posX + (1 if self.posX < self.baseX else -1 if self.posX > self.baseX else 0)
            ny = self.posY + (1 if self.posY < self.baseY else -1 if self.posY > self.baseY else 0)
            env = self.clone()
            env.posX, env.posY = nx, ny
            env.battery -= 1
            env.visZones.add(env.get_zone(nx, ny))
            env.visited_cells.add((nx, ny))
            env.obstacle_distance = 0 if (nx, ny) in env.danger else 2
            successors.append(env)

        # 5. DOCK
        if self.crashed == 0 and self.airborne == 1 and self.docked == 0 and self.posX == self.baseX and self.posY == self.baseY:
            env = self.clone()
            env.docked = 1
            env.airborne = 0
            successors.append(env)

        # 6. UNDOCK
        if self.crashed == 0 and self.docked == 1 and self.battery > 0:
            env = self.clone()
            env.docked = 0
            env.airborne = 1
            env.visZones.add(env.get_zone(self.baseX, self.baseY))
            successors.append(env)

        # 7. CHARGE
        if self.crashed == 0 and self.docked == 1 and self.battery < 100:
            env = self.clone()
            env.battery = min(100, env.battery + 5)
            successors.append(env)

        # 8. EMERGENCY STOP
        if self.crashed == 0:
            env = self.clone()
            env.crashed = 1
            env.airborne = 0
            env.docked = 0
            env.obstacle_distance = 0
            successors.append(env)

        # Invariants
        valid_successors = []
        for e in successors:
            try:
                e.check_invariant()
                valid_successors.append(e)
            except AssertionError:
                pass
        return valid_successors
    
    def render(self):
        """Affiche la grille de l'environnement dans le terminal avec des couleurs."""
        RESET = "\033[0m"
        RED = "\033[91m"
        GREEN = "\033[92m"
        YELLOW = "\033[93m"
        CYAN = "\033[96m"

        print(f"\n=== CARTE DE L'ENVIRONNEMENT ({self.maxX + 1}x{self.maxY + 1}) ===")
        
        for y in range(self.maxY, -1, -1):
            row_str = f"{y:2d} |"
            for x in range(self.maxX + 1):
                is_drone = (x == self.posX and y == self.posY)
                is_base = (x == self.baseX and y == self.baseY)
                is_danger = (x, y) in self.danger
                
                # CHANGEMENT ICI : On vérifie si la cellule (x,y) a été foulée par le drone
                is_visited_cell = (x, y) in self.visited_cells 

                if is_drone:
                    if self.crashed == 1:
                        cell = f" {RED}X{RESET} " 
                    else:
                        cell = f" {CYAN}D{RESET} " 
                elif is_base:
                    cell = f" {YELLOW}B{RESET} "
                elif is_danger:
                    cell = f" {RED}#{RESET} "
                elif is_visited_cell:
                    cell = f" {GREEN}*{RESET} "     # Chemin exploré
                else:
                    cell = " . "                    # Cellule inexplorée (blanche/neutre)
                    
                row_str += cell
            print(row_str)
            
        print("   +" + "---" * (self.maxX + 1))
        x_axis = "    "
        for x in range(self.maxX + 1): 
            x_axis += f" {x:1d} " if x < 10 else f"{x:2d} "
        print(x_axis)
        
        print(f"\nLégende : {CYAN}D{RESET}=Drone | {YELLOW}B{RESET}=Base | {RED}#{RESET}=Danger | {GREEN}*{RESET}=Chemin exploré | {RED}X{RESET}=Crash")
        print("==========================================")
        
        
    def get_coords_from_direction(self, direction):
        """Traduit une direction cardinale en coordonnées cibles."""
        if not direction: return None
        mapping = {
            'N': (self.posX, self.posY + 1),
            'S': (self.posX, self.posY - 1),
            'E': (self.posX + 1, self.posY),
            'W': (self.posX - 1, self.posY)
        }
        return mapping.get(direction.upper())