from face_off_lib import *

n_points = 100
n_boxes = 10
max_players = 500
generations = 1000
growth_factor = 2
rand_factor = 0.05

players = random_players(n_points, n_boxes, n_players=round(rand_factor * max_players))

for i in range (0, generations):
    print(f'\nGeneration: {i}')
    for i, p1 in enumerate(players):
        for j, p2 in enumerate(players):
            if i == j: continue
            result = face_off(p1, p2)
            p2.score += result[1]
            p1.score += result[0]

    print_top_players(players, 10)

    children = []
    for p in players: 
        n_children = round(growth_factor * max_players/len(players) * ((p.score) / len(players))**2 )
        children += p.reproduce(n_children)

    for c in children: c.mutate()

    # add a few randomly generated children into the mix in proportion to rand_factor
    children += random_players(n_points, n_boxes, n_players=round(rand_factor * len(children)))

    players = children

    print_generation_stats(players)

    if len(players) > max_players: players = random.sample(population=players, k=max_players)



