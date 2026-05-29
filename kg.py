import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

G.add_edge("Charminar", "Hyderabad")
G.add_edge("Hyderabad", "India")
G.add_edge("Paradise Biryani", "Hyderabad")

nx.draw(
    G,
    with_labels=True
)

plt.show()