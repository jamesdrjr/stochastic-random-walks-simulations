#Monte Carlo Simulation for Arcsin
import random
import math
import matplotlib.pyplot as plt

def simulate_walk(n_steps):
    current_walk = [0]
    S_n = 0

    for step in range(n_steps):
        choice = random.random()

        if choice >= .5: #choice is +1
            S_n+=1
        elif choice < .5: #choice is -1
            S_n-=1
        current_walk.append(S_n)

    return current_walk


#Finding Last epoch where S at n is 0
def find_last_return_index(walk):

    origin_vists = [step for step, sum in enumerate(walk) if sum == 0]

    return origin_vists[-1] if origin_vists else 0



def find_most_frequent_origin(list_of_returns):
    if not list_of_returns:
        return 1   
    tally = {}

    for step in list_of_returns:
        if step in tally:
            tally[step] += 1
        else:
            tally[step] = 1

    highest_count = 0
    
    for step, count in tally.items():
        if count > highest_count:
            highest_count = count
            
    return highest_count



def plot_histogram(Xs, n_steps):
        most_zeros = find_most_frequent_origin(Xs)
        bins = list(range(-1, n_steps + 2, 2))
        xtick_step = max(1, n_steps // 10)
        ytick_step = max(1, most_zeros // 10)
        y_axis_ceiling = ((most_zeros + ytick_step) // ytick_step) * ytick_step
        
        Thirty_or_less_epochs = 0

        for last_epoch in Xs:
            if last_epoch <= 30:
                Thirty_or_less_epochs+=1

        plt.hist(Xs, bins, color="purple", edgecolor="black", rwidth=0.8)

        plt.title(f"Discrete Arc Sine Distribution of Order {n_steps}")

        plt.xlabel("Step of Last Return to Origin (2k)")
        plt.ylabel("Number of Walks (Count)")
        plt.xlim(0, n_steps)
        plt.xticks(range(0, n_steps+1, xtick_step))
        plt.yticks(range(0, y_axis_ceiling+1, ytick_step))

        plt.grid(axis="y", linestyle=":", alpha=0.6)

        plt.show()
        
        print((Thirty_or_less_epochs) / (number_of_walks))


def montecarlo(n_steps, n_walks):
    list_of_last_returns = []

    for n in range(n_walks):
        walk = simulate_walk(n_steps)
        list_of_last_returns.append(find_last_return_index(walk))
    
    plot_histogram(list_of_last_returns, n_steps)




number_of_steps = 200 #int(input(f"Number of steps of the walk"))
number_of_walks = 100000

montecarlo(number_of_steps, number_of_walks)