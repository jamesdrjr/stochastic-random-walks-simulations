from football_players_height import *


def organize_team(team_name, players):
    team_roster = [p for p in players if p.team == team_name]
    organized_team_roster = sorted(team_roster, key=lambda player: player.height, reverse=True)
    return organized_team_roster


def direct_comparison(first_subjects, second_subjects):
    difference_in_wins = 0

    for place in range(min(len(first_subjects), len(second_subjects))):
        if first_subjects[place].height > second_subjects[place].height:
            difference_in_wins += 1
        elif first_subjects[place].height < second_subjects[place].height:
            difference_in_wins -= 1
    
    if difference_in_wins > 0:
        return first_subjects[0].team
    elif difference_in_wins < 0:
        return second_subjects[0].team
    return "Tie"


def montecarlo(simulations_number, min_ups, number_of_members):
    total_paths = 0
    taller_team_paths = 0
    
    for i in range(1, simulations_number + 1):
        team_a = generate_team(number_of_members)
        team_b = generate_team(number_of_members)
        
        team_a_wins = 0

        combined_pool = [(p, 'a') for p in team_a] + [(p, 'b') for p in team_b]
        pooled_ranking = sorted(combined_pool, key=lambda item: item[0].height, reverse=True)


        as_rank = [item for item in pooled_ranking if item[1] == 'a']
        bs_rank = [item for item in pooled_ranking if item[1] == 'b']


        for n in range(min(len(as_rank), len(bs_rank))):
            nth_a_place = pooled_ranking.index(as_rank[n])
            nth_b_place = pooled_ranking.index(bs_rank[n])


            if nth_a_place < nth_b_place:
                team_a_wins += 1

        if team_a_wins >= min_ups:
            taller_team_paths += 1
        total_paths += 1
    
    probability_of_taller_team = taller_team_paths / total_paths

    return probability_of_taller_team


minimum_pick = 20
number_of_simulations = 10000
players_num = 25

spain_subjects = organize_team("Spain", all_soccer_players)
argentina_subjects = organize_team("Argentina", all_soccer_players)
france_subjects = organize_team("France", all_soccer_players)
england_subjects = organize_team("England", all_soccer_players)

print(direct_comparison(spain_subjects, argentina_subjects))
print(montecarlo(number_of_simulations, minimum_pick, players_num))


###R stuff:
"""
a = rnorm(100,6, sd=0.25)
head(a)
Result: [1] 5.947243 6.301947 6.223129 6.069172 5.943447 5.820831

b = rnorm(100,6, sd=0.25)
head(b)
Result: ...

b
Result: ...

as=sort(a)
bs=sort(b)
head(as)
Result: ...

as-bs
Result: ...

sgn(as-bs)

d = rnorm(100, 6.16667, sd=1/4)
ds = sort(d)
sum(sign(ds-as))

2/101

#+8 -> a won 54 -> pval 47/100
#+8 -> a won 54 -> pval 47/100 (a,b same distr.)
#-80 -> a won 10 -> pval for a 91/100 (a,b same distr.)
#-80 -> c won 90 -> pval for c 11/100 (a,c same distr.)

"""