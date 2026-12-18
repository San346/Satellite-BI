import sys
import heapq
# Dijkstra Algorithm
def dijkstra(graph, start, end):
    pq = [(0, start, [])]
    visited = set()
while pq:
        cost, node, path = heapq.heappop(pq)
if node in visited:
continue
        visited.add(node)
        path = path + [node]
if node == end:
return cost, path
for neighbor in graph[node]:
            heapq.heappush(pq, (cost + graph[node][neighbor], neighbor, path))
return float("inf"), []
# Build Graph from User Input
def build_graph():
    graph = {}
    n = int(input("Enter number of edges: "))
print("Enter edges in format: From To Time Fuel")
for _ in range(n):
        u,
 v, time, fuel = input().split()
        time = int(time)
        fuel = int(fuel)
(
)
if u not in graph:
            graph[u] = {}
if v not in graph:
            graph[v] = {}
        graph[u][v] = {"time": time, "fuel": fuel}
return graph
# Extract Time or Fuel Graph
def get_weight_graph(graph, weight_type):
    new_graph = {}
for node in graph:
        new_graph[node] = {}
for neighbor in graph[node]:
            new_graph[node][neighbor] = graph[node][neighbor][weight_type]
return new_graph
# Combined Graph
def combined_graph(graph, alpha, beta):
    new_graph = {}
for node in graph:
        new_graph[node] = {}
for neighbor in graph[node]:
            time = graph[node][neighbor]["time"]
            fuel = graph[node][neighbor]["fuel"]
            cost = alpha * time + beta * fuel
            new_graph[node][neighbor] = cost
return new_graph
# Fuel Cost Calculation
def calculate_fuel(graph, path):
    total = 0
for i in range(len(path) - 1):
total + graph[path[i]][path[i+1]]["fuel"]
        total += graph[path[i]][path[i+1]]["fuel"]
return total
# MAIN
# ----------------------------
if __name__ == "__main__":
print("\n--- Intelligent Ambulance Dispatch System ---\n")
    graph = build_graph()
    start = input("Enter start node (e.g., A): ")
    end = input("Enter destination node (e.g., F): ")
# Q2 & Q3
    time_graph = get_weight_graph(graph, "time")
    min_time, path = dijkstra(time_graph, start, end)
print("\nQ2 & Q3: Shortest Path based on Time")
print("Route:", " -> ".join(path))
print("Minimum Time:", min_time)
# Q4
    fuel_cost = calculate_fuel(graph, path)
print("\nQ4: Fuel Cost of this path:", fuel_cost)
# Q5
print("\nQ5: Optimization Problem")
print("Minimize: Cost = α(Time) + β(Fuel)")
# Q6
    alpha = float(input("\nEnter α (time weight): "))
    beta = float(input("Enter β (fuel weight): "))
    combined = combined_graph(graph, alpha, beta)
    cost, route = dijkstra(combined, start, end)
print("\nOptimal Route (Combined Cost):")
print("Route:", " -> ".join(route))
print("Cost:", round(cost, 2))
# Q7
print("\nQ7: Effect of α and β")
print("Higher α → faster route")
print("Higher β → fuel-efficient route")
# Q8
print("\nQ8: For α=0.7, β=0.3")
    test_graph = combined_graph(graph, 0.7, 0.3)
    cost, route = dijkstra(test_graph, start, end)
print("Route:", " -> ".join(route))
print("Cost:", round(cost, 2))
# Q9
print("\nQ9: Real-world Challenges")
print("- Traffic changes dynamically")
print("- Fuel usage may vary")
print("- Multiple ambulances available")
print("- Real-time decision complexity")
