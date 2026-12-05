def bfs(adjacency_list, start):
    if start not in adjacency_list:
        return []  

    visited = []  
    queue = [start]  

    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            neighbors = adjacency_list[node]
            for neighbor in neighbors:
                queue.append(neighbor)

    return visited


ROUTES = {
    'Burlington': ['St Albans', 'Montpelier', 'Middlebury'],
    'Montpelier': ['Burlington', 'White River Junction', 'St Johnsbury'],
    'White River Junction': ['Montpelier', 'Brattleboro', 'St Johnsbury'],
    'Brattleboro': ['White River Junction'],
    'Newport': ['St Johnsbury'],
    'St Albans': ['Burlington', 'Swanton'],
    'St Johnsbury': ['Montpelier', 'White River Junction', 'Newport'],
    'Swanton': ['St Albans'],
    'Middlebury': ['Burlington', 'Rutland'],
    'Rutland': ['Middlebury', 'Bennington'],
    'Bennington': ['Rutland']
}


start_node = 'Middlebury'
result = bfs(ROUTES, start_node)
print(f"Routes from {start_node}:")
print(result)  
