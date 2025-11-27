import random
import copy

class Player:
    def __init__(self, parent = None, points = 0, n_boxes = 0,  clumpiness = None, \
                 coarseness = None, mutability = None):
        self.parent = parent
        self.score = 0
        if parent: 
            self.allocation = copy.deepcopy(parent.allocation)
            self.coarseness = copy.deepcopy(parent.coarseness)
            self.clumpiness = copy.deepcopy(parent.clumpiness)
            self.mutability = copy.deepcopy(parent.mutability)
            self.generation = copy.deepcopy(parent.generation) + 1
        else:
            self.clumpiness = clumpiness if clumpiness is not None else random.uniform(0, 1)
            self.coarseness = coarseness if coarseness is not None else random.uniform(0, 1)**3
            self.mutability = mutability if mutability is not None else random.uniform(0, 1)
            self.generation = 0

            add_bar = (points - 1) * self.coarseness**2 + 1
            allocation = [0] * n_boxes
            idx = random.randrange(n_boxes)
            while points > 0:
                idx = Player.bound_index(round(random.gauss(mu = idx, sigma =  0.3/self.clumpiness)), n_boxes) \
                    if clumpiness != 0 else random.randrange(n_boxes)
                points_to_add = round(random.gauss(mu = add_bar, sigma =  add_bar/5))
                if points_to_add > points: points_to_add = points
                allocation[idx] += points_to_add
                points -= points_to_add

            self.allocation = allocation

    @staticmethod               
    def bound_value(val, val_min = 0, val_max = 1):
        return max(val_min, min(val_max, val)) 

    @staticmethod               
    def bound_index(idx: int, n: int) -> int:
        if n <= 1:
            return 0
        period = 2 * n - 2
        i_normalized = idx % period
        
        if i_normalized < n:
            return i_normalized
        else:
            return period - i_normalized    
        

    def mutate(self, amplitude = 0.1):

        n_boxes = len(self.allocation)
        n_mutations = round(self.mutability * 9) + 1

        self.coarseness = Player.bound_value(self.coarseness + self.mutability * random.uniform(-1., 1.) * amplitude)
        self.clumpiness = Player.bound_value(self.clumpiness + self.mutability * random.uniform(-1., 1.) * amplitude)
        self.mutability = Player.bound_value(self.mutability + self.mutability * random.uniform(-1., 1.) * amplitude)
        idx_subtract = random.randrange(n_boxes)
        points = 0
        add_bar = (sum(self.allocation) - 1) * (self.coarseness * amplitude * 5)**2 + 1
        while n_mutations > 0:
            idx_subtract = round(random.gauss(mu = idx_subtract, sigma =  0.3/self.clumpiness)) % n_boxes \
                if self.clumpiness != 0 else random.randrange(n_boxes)
            points += min(round(random.gauss(mu = add_bar, sigma =  add_bar/5)), self.allocation[idx_subtract]) 
            self.allocation[idx_subtract] -= points
            mutated = False
            while points > 0:
                idx_add = Player.bound_index(round(random.gauss(mu = idx_subtract + random.choice([-1,1]), sigma =  0.3/self.clumpiness)), n_boxes) \
                if self.clumpiness != 0 else random.randrange(n_boxes)
                points_to_add = round(random.gauss(mu = add_bar, sigma =  add_bar/5))
                if points_to_add > points: points_to_add = points
                self.allocation[idx_add] += points_to_add
                points -= points_to_add
                mutated = True
            if mutated: n_mutations -= 1

    def reproduce(self, n_children):
        return [Player(parent = self) for i in range(0, n_children)]


def face_off(p1, p2):
    n_wins_1, n_wins_2 = 0,0
    p1_score, p2_score = 0,0

    for i, (val1, val2) in enumerate(zip(p1.allocation, p2.allocation)):
        if n_wins_1 >=3: 
            p1_score += i + 1
            continue
        if n_wins_2 >=3: 
            p2_score += i + 1
            continue

        if val1 > val2: 
            n_wins_1 += 1
            n_wins_2 = 0
            p1_score += i + 1
        elif val2 > val1: 
            n_wins_2 += 1
            n_wins_1 = 0
            p2_score += i + 1
        else:
            n_wins_1, n_wins_2 = 0,0

    if p1_score > p2_score: 
        # print('Player 1 wins')
        return [1.,0.]
    elif p1_score < p2_score: 
        # print('Player 2 wins')
        return [0.,1.]
    else:
        # print('Draw')
        return [0.5,0.5]

def bound_index(idx: int, n: int) -> int:
    if n <= 1:
        return 0
    period = 2 * n - 2
    i_normalized = idx % period
    
    if i_normalized < n:
        return i_normalized
    else:
        return period - i_normalized    

def print_top_players(player_list, n):

    top_players = sorted(player_list, key=lambda player: player.score, reverse=True)

    for i, player in enumerate(top_players[:n]):
        print(f"#{i+1}: ".ljust(6) + (f"[" + " ".join([str(s).ljust(3) for s in player.allocation]) + "] ") \
            + f"(Score: {player.score:.1f}, Mutability: {player.mutability:.2f}, " + \
            f"Clumpiness: {player.clumpiness:.2f}, Coarseness: {player.coarseness:.2f}, Generation: {player.generation:<4})")
        
def print_generation_stats(player_list):

    generations = sorted([p.generation for p in player_list])

    print(f'Mean Age: {sum(generations)/len(generations):.1f}, Median Age: {generations[len(generations)//2]:<3}, ' + \
          f'Max Age: {generations[-1]:<3}')
        
        
def random_players(n_points, n_boxes, n_players, **kwargs):
     return [Player(points = n_points, n_boxes = n_boxes, **kwargs) for _ in range(0,n_players) ]


if __name__ == '__main__':

    p = Player(points = 100, n_boxes =10)
    children = p.reproduce(5)
    print(p.allocation)
    for c in children: 
        c.mutate()
        print(c.allocation, c.parent.allocation)


            

    

            
            