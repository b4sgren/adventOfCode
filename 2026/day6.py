import sys

def readGraph(filename):
    with open(filename, 'r') as f:
        data = f.readlines()

    graph = {}
    for line in data:
        line = line.split('\n')[0]
        tokens = line.split('-')
        from_id = int(tokens[0])
        if from_id not in graph:
            graph[from_id] = []
        to_ids = tokens[1].split(',')
        for id_str in to_ids:
            id = int(id_str)
            if id not in graph:
                graph[id] = []
            if id not in graph[from_id]:
                graph[from_id].append(id)
            if from_id not in graph[id]:
                graph[id].append(from_id)
            
    # print(graph)
    return graph

def BFS(stack, visited, graph):
    max_dist = 0

    while len(stack) > 0:
        [id, dist] = stack[0]
        stack.pop(0)
        if id in visited:
            continue

        if dist > max_dist:
            max_dist = dist
        visited.append(id)
        for node in graph[id]:
            if not node in visited:
                stack.append([node, dist+1])

    return max_dist
        

def part1(filename):
    graph = readGraph(filename)

    # Find the center node. Find the node with the minimum max distance to the farthest node from it
    # Do a BFS starting on all nodes
    nodes = list(graph.keys())
    min_distance = 1e7
    min_id = nodes[0]
    for node in nodes:
        stack = [[node, 0]]
        visited = []
        dist = BFS(stack, visited, graph)
        if dist < min_distance:
            min_distance = dist
            min_id = node

    print(f"Node: {min_id}, Distance: {min_distance}")

    

def main(filename):
    if len(filename) == 0:
        print("Please input a filename")
        return
    
    part1(filename)
    # part2(filename)

if __name__=="__main__":
    main(sys.argv[1])
