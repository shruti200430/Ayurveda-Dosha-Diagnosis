import networkx as nx
import matplotlib.pyplot as plt


def build_graph():
    G = nx.DiGraph()

    # Causes → Dosha
    G.add_edge("Irregular diet", "Vata")
    G.add_edge("Stress", "Vata")

    G.add_edge("Spicy food", "Pitta")
    G.add_edge("Heat", "Pitta")

    G.add_edge("Overeating", "Kapha")
    G.add_edge("Lack of exercise", "Kapha")

    # Dosha → Symptoms
    G.add_edge("Vata", "Dry skin")
    G.add_edge("Vata", "Anxiety")
    G.add_edge("Vata", "Constipation")

    G.add_edge("Pitta", "Acidity")
    G.add_edge("Pitta", "Anger")
    G.add_edge("Pitta", "Burning sensation")

    G.add_edge("Kapha", "Weight gain")
    G.add_edge("Kapha", "Lethargy")
    G.add_edge("Kapha", "Cold")

    # Dosha → Treatments
    G.add_edge("Vata", "Oil massage")
    G.add_edge("Vata", "Warm food")

    G.add_edge("Pitta", "Cooling diet")
    G.add_edge("Pitta", "Hydration")

    G.add_edge("Kapha", "Exercise")
    G.add_edge("Kapha", "Light diet")

    return G


def draw_graph(G):
    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(12, 8))

    # Categories
    dosha_nodes = ["Vata", "Pitta", "Kapha"]

    cause_nodes = [
        "Irregular diet", "Stress",
        "Spicy food", "Heat",
        "Overeating", "Lack of exercise"
    ]

    symptom_nodes = [
        "Dry skin", "Anxiety", "Constipation",
        "Acidity", "Anger", "Burning sensation",
        "Weight gain", "Lethargy", "Cold"
    ]

    treatment_nodes = [
        "Oil massage", "Warm food",
        "Cooling diet", "Hydration",
        "Exercise", "Light diet"
    ]

    # Assign colors
    color_map = []
    for node in G.nodes():
        if node == "Vata":
            color_map.append("lightblue")
        elif node == "Pitta":
            color_map.append("salmon")
        elif node == "Kapha":
            color_map.append("lightgreen")
        elif node in cause_nodes:
            color_map.append("yellow")
        elif node in symptom_nodes:
            color_map.append("orange")
        elif node in treatment_nodes:
            color_map.append("violet")
        else:
            color_map.append("grey")

    # Draw nodes + edges
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=color_map,
        node_size=2000,
        font_size=8,
        font_weight="bold",
        edge_color="gray",
        arrows=True,
        arrowsize=20
    )

    # Title
    plt.title("Ayurvedic Knowledge Graph", fontsize=16)

    return plt.gcf()