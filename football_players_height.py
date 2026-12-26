#Monte Carlo Simulation for Galton Rank Order Test Application
import random
import string

class soccer_player:
    def __init__(self, name, team, height, age):
        self.team = team
        self.name = name
        self.height = height
        self.age = age

spain_soccer_players = [
    soccer_player("Joan García", "Spain", 193, 2001),
    soccer_player("Unai Simón", "Spain", 190, 1997),
    soccer_player("David Raya", "Spain", 183, 1995),
    soccer_player("Aymeric Laporte", "Spain", 191, 1994),
    soccer_player("Marc Pubill", "Spain", 190, 2003),
    soccer_player("Pau Cubarsí", "Spain", 184, 2007),
    soccer_player("Eric García", "Spain", 182, 2001),
    soccer_player("Marcos Llorente", "Spain", 180, 1995),
    soccer_player("Pedro Porro", "Spain", 176, 1999),
    soccer_player("Marc Cucurella", "Spain", 177, 1998),
    soccer_player("Alejandro Grimaldo", "Spain", 171, 1995),
    soccer_player("Rodri", "Spain", 190, 1996),
    soccer_player("Mikel Merino", "Spain", 187, 1996),
    soccer_player("Fabián Ruiz", "Spain", 189, 1996),
    soccer_player("Martín Zubimendi", "Spain", 180, 1999),
    soccer_player("Pedri", "Spain", 174, 2002),
    soccer_player("Gavi", "Spain", 173, 2004),
    soccer_player("Álex Baena", "Spain", 174, 2001),
    soccer_player("Dani Olmo", "Spain", 180, 1998),
    soccer_player("Yeremy Pino", "Spain", 172, 2002),
    soccer_player("Lamine Yamal", "Spain", 180, 2007),
    soccer_player("Nico Williams", "Spain", 181, 2002),
    soccer_player("Ferran Torres", "Spain", 184, 2000),
    soccer_player("Mikel Oyarzabal", "Spain", 180, 1997),
    soccer_player("Borja Iglesias", "Spain", 187, 1993),
    soccer_player("Víctor Muñoz", "Spain", 173, 2003),
]



argentina_soccer_players = [
    soccer_player("Emiliano Martínez", "Argentina", 195, 1992),
    soccer_player("Gerónimo Rulli", "Argentina", 187, 1992),
    soccer_player("Juan Musso", "Argentina", 191, 1994),
    soccer_player("Cristian Romero", "Argentina", 185, 1998),
    soccer_player("Lisandro Martínez", "Argentina", 175, 1998),
    soccer_player("Marcos Senesi", "Argentina", 185, 1997),
    soccer_player("Facundo Medina", "Argentina", 184, 1999),
    soccer_player("Nicolás Otamendi", "Argentina", 183, 1988),
    soccer_player("Nicolás Tagliafico", "Argentina", 172, 1992),
    soccer_player("Nahuel Molina", "Argentina", 178, 1998),
    soccer_player("Gonzalo Montiel", "Argentina", 175, 1997),
    soccer_player("Leandro Paredes", "Argentina", 180, 1994),
    soccer_player("Enzo Fernández", "Argentina", 178, 2001),
    soccer_player("Alexis Mac Allister", "Argentina", 176, 1998),
    soccer_player("Valentín Barco", "Argentina", 170, 2004),
    soccer_player("Exequiel Palacios", "Argentina", 177, 1998),
    soccer_player("Rodrigo De Paul", "Argentina", 180, 1994),
    soccer_player("Giovani Lo Celso", "Argentina", 177, 1996),
    soccer_player("Nico Paz", "Argentina", 186, 2004),
    soccer_player("Nico González", "Argentina", 180, 1998),
    soccer_player("Thiago Almada", "Argentina", 171, 2001),
    soccer_player("Giuliano Simeone", "Argentina", 173, 2002),
    soccer_player("Lionel Messi", "Argentina", 170, 1987),
    soccer_player("Julián Álvarez", "Argentina", 170, 2000),
    soccer_player("Lautaro Martínez", "Argentina", 174, 1997),
    soccer_player("José Manuel López", "Argentina", 188, 2000),
]



france_soccer_players = [
    soccer_player("Mike Maignan", "France", 191, 1995),
    soccer_player("Brice Samba", "France", 187, 1994),
    soccer_player("Alphonse Areola", "France", 195, 1993),
    soccer_player("William Saliba", "France", 192, 2001),
    soccer_player("Dayot Upamecano", "France", 186, 1998),
    soccer_player("Ibrahima Konaté", "France", 194, 1999),
    soccer_player("Jules Koundé", "France", 180, 1998),
    soccer_player("Theo Hernández", "France", 184, 1997),
    soccer_player("Lucas Hernández", "France", 184, 1996),
    soccer_player("Benjamin Pavard", "France", 186, 1996),
    soccer_player("Malo Gusto", "France", 179, 2003),
    soccer_player("Lucas Digne", "France", 178, 1993),
    soccer_player("Aurélien Tchouaméni", "France", 187, 2000),
    soccer_player("Eduardo Camavinga", "France", 182, 2002),
    soccer_player("Adrien Rabiot", "France", 191, 1995),
    soccer_player("N'Golo Kanté", "France", 168, 1991),
    soccer_player("Warren Zaïre-Emery", "France", 178, 2006),
    soccer_player("Manu Koné", "France", 185, 2001),
    soccer_player("Kylian Mbappé", "France", 178, 1998),
    soccer_player("Ousmane Dembélé", "France", 178, 1997),
    soccer_player("Marcus Thuram", "France", 192, 1997),
    soccer_player("Michael Olise", "France", 184, 2001),
    soccer_player("Bradley Barcola", "France", 182, 2002),
    soccer_player("Randal Kolo Muani", "France", 187, 1998),
    soccer_player("Désiré Doué", "France", 181, 2005),
    soccer_player("Antoine Griezmann", "France", 176, 1991)
]



england_soccer_players = [
    soccer_player("Jordan Pickford", "England", 185, 1994),
    soccer_player("Dean Henderson", "England", 188, 1997),
    soccer_player("James Trafford", "England", 182, 2002),
    soccer_player("John Stones", "England", 188, 1994),
    soccer_player("Marc Guéhi", "England", 182, 2000),
    soccer_player("Ezri Konsa", "England", 183, 1997),
    soccer_player("Dan Burn", "England", 201, 1992),
    soccer_player("Reece James", "England", 180, 1999),
    soccer_player("Djed Spence", "England", 184, 2000),
    soccer_player("Trevoh Chalobah", "England", 190, 1999),
    soccer_player("Jarell Quansah", "England", 190, 2003),
    soccer_player("Declan Rice", "England", 185, 1999),
    soccer_player("Jude Bellingham", "England", 186, 2003),
    soccer_player("Kobbie Mainoo", "England", 175, 2005),
    soccer_player("Elliot Anderson", "England", 179, 2002),
    soccer_player("Morgan Rogers", "England", 187, 2002),
    soccer_player("Eberechi Eze", "England", 178, 1998),
    soccer_player("Jordan Henderson", "England", 182, 1990),
    soccer_player("Harry Kane", "England", 188, 1993),
    soccer_player("Bukayo Saka", "England", 178, 2001),
    soccer_player("Marcus Rashford", "England", 180, 1997),
    soccer_player("Anthony Gordon", "England", 180, 2001),
    soccer_player("Ollie Watkins", "England", 180, 1995),
    soccer_player("Noni Madueke", "England", 180, 2002),
    soccer_player("Ivan Toney", "England", 183, 1996),
]


def generate_team(number_of_players):
    final_team = []
    number_of_letters_in_team_name = random.randint(6, 16)
    
    letters_of_team_name = [random.choice(string.ascii_letters) for n in range(number_of_letters_in_team_name)]
    team_name = "".join(letters_of_team_name)

    for n in range(number_of_players):
        random_player = generate_player(team_name)
        final_team.append(random_player)
        
    return final_team


def generate_player(country):
    number_of_letters_in_player_name = random.randint(10, 24)

    letters_of_player_name = [random.choice(string.ascii_letters) for n in range(number_of_letters_in_player_name)]
    name_of_player = "".join(letters_of_player_name)

    height_of_player = random.randint(150, 220)
    age_of_player = random.randint(16, 45)
    
    return soccer_player(name_of_player, country, height_of_player, age_of_player)


all_soccer_players = spain_soccer_players + argentina_soccer_players + france_soccer_players + england_soccer_players