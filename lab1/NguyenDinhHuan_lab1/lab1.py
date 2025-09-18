import networkx as nx
import matplotlib.pyplot as plt

G = nx.read_edgelist("toy_edges.txt", comments="#")


# 1. Số node & edge
nodes = G.number_of_nodes()
edges = G.number_of_edges()
print("Number of nodes:", nodes)
print("Number of edges:", edges)

# 2. Average clustering
avg_clust = nx.average_clustering(G)
print("Average clustering: " ,avg_clust)

# 3. Degree info
degrees = dict(G.degree())
max_degree = max(degrees.values())
min_degree = min(degrees.values())
highest_nodes = []
lowest_nodes = []
for n, d in degrees.items():
    if(d == max_degree):
        highest_nodes.append(n)
    if(d == min_degree):
        lowest_nodes.append(n)
print(degrees)
print("max degress: ", max_degree)
print("min_degrees: ", min_degree)
print("highest node: ", highest_nodes)
print("lowest node: ", lowest_nodes)


# Vẽ plot
plt.figure(figsize=(6,6))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_size=800, node_color="lightblue", edge_color="gray", font_size=10)
plt.title("Toy Network")
plt.savefig("network_matplotlib.png")
plt.show()

##Bonus
DG = nx.read_edgelist("toy_edges.txt", create_using=nx.DiGraph)

print("\n------Directed------\n")
print("Number of nodes:", DG.number_of_nodes())
print("Number of edges:", DG.number_of_edges())

directed_degree = dict(DG.degree())
max_deg_d = max(directed_degree.values())
min_deg_d = min(directed_degree.values())
highest_nodes_d = []
lowest_nodes_d = []
for n, d in directed_degree.items():
    if(d == max_deg_d):
        highest_nodes_d.append(n)
    if(d == min_deg_d):
        lowest_nodes_d.append(n)
print("max degress in directed graph: ", max_deg_d)
print("min_degrees in directed graph: ", min_deg_d)
print("highest node in directed graph: ", highest_nodes_d)
print("lowest node in directed graph: ", lowest_nodes_d)

# Graph directed

plt.figure(figsize=(6,6))
pos = nx.spring_layout(DG, seed=42)
nx.draw(DG, pos, with_labels=True, node_size=800, node_color="lightblue", edge_color="gray", font_size=10,arrows=True)
plt.title("Toy Network directed")
plt.savefig("network_matplotlib_directed.png")
plt.show()


##Ghi ra file Gephi

nx.write_gexf(G, "graph.gexf")
nx.write_gexf(DG, "dgraph.gexf")