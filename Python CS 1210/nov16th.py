"""
Tristin Houston
Lab 11
"""
"""
FRIENDS = {
    'Albert' : ['Victor', 'Egbert'],
    'Victor' : ['Albert', 'Farrah', 'Qani', 'Ichabod'],
    'Egbert' : ['Albert', 'Farrah', 'Qani'],
    'Farrah' : ['Victor', 'Egbert', 'Ichabod'],
    'Qani' : ['Victor', 'Egbert', 'Ichabod'],
    'Ichabod' : ['Qani', 'Farrah', 'Victor'],
    'Kamala' : []
    }
"""
"""
for key in FRIENDS.keys():
    print(key)
    
for value in FRIENDS.values():
    print(value)
    """
"""
for key, value in FRIENDS.items():
    print(key, value)
    """

import random

PEOPLE = ['Albert', 'Bethany', 'Chandra', 'Dorothy', 'Egbert', 
          'Farrah', 'Gikuyu', 'Horace', 'Ichabod', 'Jane', 
          'Kamala', 'Langston', 'Minerva', 'Nestor', 'Olajuwan', 
          'Piotr', 'Qani', 'Rakesh', 'Soren', 'Tilde', 'Ursula', 
          'Victor', 'Winston', 'Xavier', 'Yolanda', 'Zoe']

def sample_to_dict(values, size):
    samp_keys = random.sample(values, size)
    return {key: [] for key in samp_keys}


def add_edges(graph, prob):
    keys = list(graph.keys())
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            if random.random() < prob:
                graph[keys[i]].append(keys[j])
                graph[keys[j]].append(keys[i])


d = sample_to_dict(PEOPLE, 7)
print(d)

add_edges(d, 0.4)
print(d)

    