import networkx as nx


# Створення графа
G = nx.DiGraph()

# Source -> Термінали
G.add_edge("Source", "Terminal1", capacity=1000)
G.add_edge("Source", "Terminal2", capacity=1000)

# Термінали -> Склади
G.add_edge("Terminal1", "Warehouse1", capacity=25)
G.add_edge("Terminal1", "Warehouse2", capacity=20)
G.add_edge("Terminal1", "Warehouse3", capacity=15)

G.add_edge("Terminal2", "Warehouse2", capacity=10)
G.add_edge("Terminal2", "Warehouse3", capacity=15)
G.add_edge("Terminal2", "Warehouse4", capacity=30)

# Склад 1
G.add_edge("Warehouse1", "Store1", capacity=15)
G.add_edge("Warehouse1", "Store2", capacity=10)
G.add_edge("Warehouse1", "Store3", capacity=20)

# Склад 2
G.add_edge("Warehouse2", "Store4", capacity=15)
G.add_edge("Warehouse2", "Store5", capacity=10)
G.add_edge("Warehouse2", "Store6", capacity=25)

# Склад 3
G.add_edge("Warehouse3", "Store7", capacity=20)
G.add_edge("Warehouse3", "Store8", capacity=15)
G.add_edge("Warehouse3", "Store9", capacity=10)

# Склад 4
G.add_edge("Warehouse4", "Store10", capacity=20)
G.add_edge("Warehouse4", "Store11", capacity=10)
G.add_edge("Warehouse4", "Store12", capacity=15)
G.add_edge("Warehouse4", "Store13", capacity=5)
G.add_edge("Warehouse4", "Store14", capacity=10)

# Магазини -> Sink
for i in range(1, 15):
    G.add_edge(f"Store{i}", "Sink", capacity=1000)

# Edmonds-Karp
flow_value, flow_dict = nx.maximum_flow(
    G,
    "Source",
    "Sink",
    flow_func=nx.algorithms.flow.edmonds_karp
)

print("=" * 50)
print("МАКСИМАЛЬНИЙ ПОТІК")
print("=" * 50)
print(flow_value)

print("\n")
print("=" * 50)
print("FLOW_DICT")
print("=" * 50)

for node, flows in flow_dict.items():
    print(node, "->", flows)

print("\n")
print("=" * 50)
print("ПОТОКИ ВІД СКЛАДІВ ДО МАГАЗИНІВ")
print("=" * 50)

for warehouse in [
    "Warehouse1",
    "Warehouse2",
    "Warehouse3",
    "Warehouse4"
]:
    print(f"\n{warehouse}")

    for store, flow in flow_dict[warehouse].items():

        if flow > 0 and store.startswith("Store"):
            print(
                f"   {store}: {flow}"
            )