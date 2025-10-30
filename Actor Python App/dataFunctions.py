from actor import Actor
from datetime import datetime

actors = [
    Actor("Susan", "Sarandon", datetime(1946,10,4), 170, 63, True),
    Actor("Scarlett", "Johansson", datetime(1984,11,22), 160, 57, True),
    Actor("Salma", "Hayek", datetime(1966,9,2), 157, 56, True),
    Actor("Sophia", "Loren", datetime(1934,9,20), 175, 65, False),
    Actor("Sofía", "Vergara", datetime(1972,7,10), 157, 59, True),
    Actor("Farrah", "Fawcett", datetime(1947,2,2), 168, 61, False),
    Actor("Anne", "Hathaway", datetime(1982,11,12), 173, 56, True),
    Actor("Emma", "Stone", datetime(1988,11,6), 168, 55, True),
    Actor("Meryl", "Streep", datetime(1949,6,22), 168, 58, True),
    Actor("Morgan", "Freeman", datetime(1937,6,1), 188, 79, False),
    Actor("Brad", "Pitt", datetime(1963,12,18), 180, 78, True),
    Actor("Keanu", "Reeves", datetime(1964,9,2), 186, 84, True),
    Actor("Cate", "Blanchett", datetime(1969,5,14), 174, 59, True),
    Actor("James", "Stewart", datetime(1908,5,20), 180, 75, False),
    Actor("Florence", "Pugh", datetime(1996,1,3), 162, 57, True),
    ]


def convert_actors_to_table_data():
    actors_data = []
    for actor in actors:
        strings = actor.convert_values_to_strings()
        actors_data.append(strings)
    return actors_data

def try_to_create_actor(first_name, last_name, date_of_birth, height, weight, is_still_active):
    if len(first_name) < 2 or len(last_name) < 2 or date_of_birth == "" or height == "" or weight == "":
        return False
    
    try:
        date_of_birth = datetime.strptime(date_of_birth, '%Y/%m/%d')
        if date_of_birth > datetime.now():
            return False
      
        height = int(height)
        weight = float(weight)
        if height <= 0 or weight <= 0:
            return False
  
        actor = Actor(first_name, last_name, date_of_birth, height, weight, is_still_active)
        actors.append(actor)
        return True
    except:
        return False