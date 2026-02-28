import random 


graph = {}
rankVector = {}

nodeIds = [] 
graphLength = 0

damping = 0.85

nOfWalks = 3000000


def txt_to_graph_parser(filename="web-Stanford.txt"):
    global graph, rankVector, graphLength, nodeIds

    graph = {}
    rankVector = {}
    nodes_set = set()

    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue 

                from_node, to_node = map(int, line.split())

                if from_node not in graph:
                    graph[from_node] = []

            

                nodes_set.add(from_node)
                nodes_set.add(to_node)


                graph[from_node].append(to_node)
                
            graphLength = len(nodes_set)
            print("graphLength", graphLength)
            nodeIds = list(nodes_set)
          
            # Initializing the rankVector with basic ranking
            init = 1.0 / graphLength
            for n in nodeIds:
                rankVector[n] = init

    except FileNotFoundError:
        print(filename, "not found.")
        return []
    return 


def get_random_in_graph():
 
    global nodeIds
    return random.choice(nodeIds)

def move_to_next_node(current_node):
    global graph, rankVector


    if random.random() > damping:
        return get_random_in_graph()
    
    # current_node is a dangling node if it does not have any "children"
    if current_node not in graph or len(graph[current_node]) == 0:
        return get_random_in_graph()
    
    return random.choice(graph[current_node])


def pageRank_walk():
    global nOfWalks, rankVector

    visits = {n: 0 for n in nodeIds}
 

    current = get_random_in_graph()

    for _ in range(nOfWalks):
        if _ % 10000 == 0:
            print("walkCounter", _)
        visits[current] += 1
        current = move_to_next_node(current)


    rankVector = {n: visits[n] / nOfWalks for n in nodeIds}
        
    
    
    return

txt_to_graph_parser()
print("Total nodes:", graphLength)

#Start the walk
pageRank_walk()
top10 = sorted(rankVector.items(), key=lambda x: x[1], reverse=True)[:10]
print("\n Top 10:")
for node, score in top10:
    print(node, score)
