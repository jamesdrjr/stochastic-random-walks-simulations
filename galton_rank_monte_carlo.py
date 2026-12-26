#Monte Carlo Simulation for Galton Rank Order Test
import random
import math
# fertilized ---> a       non-fertilized ---> b
def assign_subjects(number_per_group):
    all_subjects = {"controlled": [], "uncontrolled": []}

    for n in range(1, number_per_group + 1):
        all_subjects["controlled"].append(f"a{n}")
        all_subjects["uncontrolled"].append(f"b{n}")

    return all_subjects

def organize(groups):
    ab_list = groups["controlled"] + groups["uncontrolled"]
    organized_list = []

    ab_left = len(ab_list)

    while ab_left > 0:
        random_index = random.randint(0, len(ab_list)-1)
        ab_left -= 1

        organized_list.append(ab_list.pop(random_index))

    return organized_list

def simulate_walk(subjects):

    order = organize(subjects)
    random_walk = []
    
    for step in range(0, len(order)):
        if order[step][0] == 'a':
            random_walk.append(+1)

        elif order[step][0] == 'b':
            random_walk.append(-1)
    
    #print(f"Random Walk:\n{'  '.join([str(num) for num in random_walk])}")
    return [random_walk, order]


def montecarlo(subject_groups, min_ups, simulations_number):
    all_paths = {}
    false_hypothesis_paths = {}
    
    for i in range(1, simulations_number+1):
        current_walk = simulate_walk(subject_groups)
        a_wins = 0

        ordered_list = current_walk[1]
        walk_layout = current_walk[0] * 0

        all_paths[f"path{i}"] = walk_layout
        ordered_list = current_walk[1]
        
        As_rank = [subject for subject in ordered_list if subject[0] == 'a']
        Bs_rank = [subject for subject in ordered_list if subject[0] == 'b']

        for n in range(0, len(As_rank)):
            nth_a_place = current_walk[1].index(As_rank[n])
            nth_b_place = current_walk[1].index(Bs_rank[n])

            if nth_a_place < nth_b_place:
                a_wins += 1

        if a_wins >= min_ups:
            false_hypothesis_paths[f"path{i}"] = walk_layout

    
    
    probability_of_false_hypothesis = len(false_hypothesis_paths) / len(all_paths)

    return probability_of_false_hypothesis


r = 99
minimum_pick = 75
simulations = 100000

plant_subjects = assign_subjects(r)

print(f"Chances of non-working fertilizer to show organization:\n{montecarlo(plant_subjects, minimum_pick, simulations)}")



"""n = r
m = minimum_pick

ideal_paths = (math.comb(n, m)**2) + (math.comb(n, m+1)**2) + (math.comb(n, m+2)**2)
total_paths = math.comb(2*n, n)
total_real_paths = 2**n 
result = ideal_paths / total_paths

print(result)
print(3/16)"""


'''
(  15  )
(  13  )




3/16
'''