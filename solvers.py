# Combinatorial Optimization Solver Module: Contains 5 algorithmic approaches

import random
import math
import numpy as np
import time
from typing import List, Dict, Any, Callable, Tuple, Optional
from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class OptimizationResult:
    """Standardized result structure for all algorithms"""
    algorithm_name: str
    problem_type: str
    best_solution: Any
    best_value: float
    execution_time: float
    iterations: int
    solution_path: List[float] = None
    memory_usage: int = 0
    nodes_explored: int = 0

class Problem(ABC):
    """Abstract base class for optimization problems"""
    
    @abstractmethod
    def evaluate(self, solution: Any) -> float:
        """Evaluate the quality of a solution"""
        pass
    
    @abstractmethod
    def get_initial_solution(self) -> Any:
        """Get an initial solution for the problem"""
        pass
    
    @abstractmethod
    def get_neighbors(self, solution: Any) -> List[Any]:
        """Get neighboring solutions"""
        pass

class TSPProblem(Problem):
    """Traveling Salesman Problem implementation"""
    
    def __init__(self, cities: List[Tuple[float, float]]):
        self.cities = cities
        self.n = len(cities)
        self.distance_matrix = self._calculate_distances()
    
    def _calculate_distances(self) -> np.ndarray:
        """Calculate distance matrix between all cities"""
        distances = np.zeros((self.n, self.n))
        for i in range(self.n):
            for j in range(self.n):
                if i != j:
                    dx = self.cities[i][0] - self.cities[j][0]
                    dy = self.cities[i][1] - self.cities[j][1]
                    distances[i][j] = math.sqrt(dx*dx + dy*dy)
        return distances
    
    def evaluate(self, solution: List[int]) -> float:
        """Calculate total tour distance (minimize)"""
        total_distance = 0
        for i in range(len(solution)):
            current = solution[i]
            next_city = solution[(i + 1) % len(solution)]
            total_distance += self.distance_matrix[current][next_city]
        return total_distance
    
    def get_initial_solution(self) -> List[int]:
        """Random tour as initial solution"""
        solution = list(range(self.n))
        random.shuffle(solution)
        return solution
    
    def get_neighbors(self, solution: List[int]) -> List[List[int]]:
        """Generate neighbors using 2-opt swaps"""
        neighbors = []
        for i in range(len(solution)):
            for j in range(i + 2, len(solution)):
                neighbor = solution.copy()
                neighbor[i:j] = reversed(neighbor[i:j])
                neighbors.append(neighbor)
        return neighbors

class KnapsackProblem(Problem):
    """0/1 Knapsack Problem implementation"""
    
    def __init__(self, items: List[Tuple[int, int]], capacity: int):
        self.items = items  # (weight, value) pairs
        self.capacity = capacity
        self.n = len(items)
    
    def evaluate(self, solution: List[int]) -> float:
        """Calculate knapsack value (maximize, return negative for minimization)"""
        total_weight = sum(self.items[i][0] for i in range(self.n) if solution[i])
        if total_weight > self.capacity:
            return float('-inf')  # Invalid solution
        total_value = sum(self.items[i][1] for i in range(self.n) if solution[i])
        return -total_value  # Negative because we minimize in our framework
    
    def get_initial_solution(self) -> List[int]:
        """Random binary vector"""
        return [random.randint(0, 1) for _ in range(self.n)]
    
    def get_neighbors(self, solution: List[int]) -> List[List[int]]:
        """Generate neighbors by flipping single bits"""
        neighbors = []
        for i in range(len(solution)):
            neighbor = solution.copy()
            neighbor[i] = 1 - neighbor[i]
            neighbors.append(neighbor)
        return neighbors

class GraphMatchingProblem(Problem):
    """Maximum Weight Matching Problem implementation"""
    
    def __init__(self, graph: Dict[int, Dict[int, float]]):
        self.graph = graph
        self.nodes = list(graph.keys())
        self.n = len(self.nodes)
    
    def evaluate(self, solution: List[Tuple[int, int]]) -> float:
        """Calculate total matching weight (maximize, return negative)"""
        total_weight = 0
        used_nodes = set()
        
        for edge in solution:
            u, v = edge
            if u in used_nodes or v in used_nodes:
                return float('inf')  # Invalid matching
            if v not in self.graph.get(u, {}):
                return float('inf')  # Edge doesn't exist
            
            total_weight += self.graph[u][v]
            used_nodes.add(u)
            used_nodes.add(v)
        
        return -total_weight  # Negative for minimization framework
    
    def get_initial_solution(self) -> List[Tuple[int, int]]:
        """Random maximal matching"""
        available = set(self.nodes)
        matching = []
        
        while len(available) >= 2:
            u = random.choice(list(available))
            available.remove(u)
            neighbors = [v for v in self.graph.get(u, {}) if v in available]
            if neighbors:
                v = random.choice(neighbors)
                available.remove(v)
                matching.append((u, v))
        
        return matching
    
    def get_neighbors(self, solution: List[Tuple[int, int]]) -> List[List[Tuple[int, int]]]:
        """Generate neighbors by edge swaps"""
        neighbors = []
        # Simple neighbor generation - remove one edge, try to add a different one
        for i in range(len(solution)):
            for u in self.nodes:
                for v in self.graph.get(u, {}):
                    if u < v:  # Avoid duplicate edges
                        neighbor = solution.copy()
                        neighbor[i] = (u, v)
                        neighbors.append(neighbor)
        return neighbors[:50]  # Limit to prevent explosion

def greedy_algorithm(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Greedy Algorithm implementation for combinatorial optimization
    """
    start_time = time.time()
    problem_type = problem_data.get('problem_type')
    problem = _create_problem_instance(problem_data)
    
    if problem_type == 'tsp':
        solution = _greedy_tsp(problem)
    elif problem_type == 'knapsack':
        solution = _greedy_knapsack(problem)
    elif problem_type == 'graph_matching':
        solution = _greedy_matching(problem)
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")
    
    execution_time = time.time() - start_time
    best_value = problem.evaluate(solution)
    
    return {
        'algorithm': 'Greedy Algorithm',
        'problem_type': problem_type,
        'best_solution': solution,
        'best_value': abs(best_value) if best_value != float('-inf') else 0,
        'execution_time': execution_time,
        'iterations': 1,
        'nodes_explored': len(solution) if isinstance(solution, list) else 1,
        'convergence_data': [abs(best_value) if best_value != float('-inf') else 0],
        'time_data': [execution_time]
    }

def divide_conquer_algorithm(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Divide & Conquer approach for combinatorial optimization
    """
    start_time = time.time()
    problem_type = problem_data.get('problem_type')
    problem = _create_problem_instance(problem_data)
    
    if problem_type == 'tsp':
        solution = _divide_conquer_tsp(problem)
    elif problem_type == 'knapsack':
        solution = _divide_conquer_knapsack(problem)
    elif problem_type == 'graph_matching':
        solution = _divide_conquer_matching(problem)
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")
    
    execution_time = time.time() - start_time
    best_value = problem.evaluate(solution)
    
    return {
        'algorithm': 'Divide & Conquer',
        'problem_type': problem_type,
        'best_solution': solution,
        'best_value': abs(best_value) if best_value != float('-inf') else 0,
        'execution_time': execution_time,
        'iterations': int(math.log2(len(solution))) if isinstance(solution, list) else 1,
        'nodes_explored': len(solution) * 2 if isinstance(solution, list) else 1,
        'convergence_data': [abs(best_value) if best_value != float('-inf') else 0],
        'time_data': [execution_time]
    }

def dynamic_programming_algorithm(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Dynamic Programming with memoization for combinatorial optimization
    """
    start_time = time.time()
    problem_type = problem_data.get('problem_type')
    problem = _create_problem_instance(problem_data)
    
    if problem_type == 'tsp':
        solution, memo_size = _dp_tsp(problem)
    elif problem_type == 'knapsack':
        solution, memo_size = _dp_knapsack(problem)
    elif problem_type == 'graph_matching':
        solution, memo_size = _dp_matching(problem)
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")
    
    execution_time = time.time() - start_time
    best_value = problem.evaluate(solution)
    
    return {
        'algorithm': 'Dynamic Programming',
        'problem_type': problem_type,
        'best_solution': solution,
        'best_value': abs(best_value) if best_value != float('-inf') else 0,
        'execution_time': execution_time,
        'iterations': memo_size,
        'memory_usage': memo_size,
        'nodes_explored': memo_size,
        'convergence_data': [abs(best_value) if best_value != float('-inf') else 0],
        'time_data': [execution_time]
    }

def backtracking_algorithm(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Backtracking search for combinatorial optimization
    """
    start_time = time.time()
    problem_type = problem_data.get('problem_type')
    problem = _create_problem_instance(problem_data)
    max_time = problem_data.get('max_time', 10.0)  # Time limit for backtracking
    
    if problem_type == 'tsp':
        solution, nodes_explored = _backtrack_tsp(problem, max_time)
    elif problem_type == 'knapsack':
        solution, nodes_explored = _backtrack_knapsack(problem, max_time)
    elif problem_type == 'graph_matching':
        solution, nodes_explored = _backtrack_matching(problem, max_time)
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")
    
    execution_time = time.time() - start_time
    best_value = problem.evaluate(solution)
    
    return {
        'algorithm': 'Backtracking Search',
        'problem_type': problem_type,
        'best_solution': solution,
        'best_value': abs(best_value) if best_value != float('-inf') else 0,
        'execution_time': execution_time,
        'iterations': nodes_explored,
        'nodes_explored': nodes_explored,
        'convergence_data': [abs(best_value) if best_value != float('-inf') else 0],
        'time_data': [execution_time]
    }

def branch_bound_algorithm(problem_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Branch & Bound with pruning for combinatorial optimization
    """
    start_time = time.time()
    problem_type = problem_data.get('problem_type')
    problem = _create_problem_instance(problem_data)
    max_time = problem_data.get('max_time', 10.0)
    
    if problem_type == 'tsp':
        solution, nodes_explored, pruned = _branch_bound_tsp(problem, max_time)
    elif problem_type == 'knapsack':
        solution, nodes_explored, pruned = _branch_bound_knapsack(problem, max_time)
    elif problem_type == 'graph_matching':
        solution, nodes_explored, pruned = _branch_bound_matching(problem, max_time)
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")
    
    execution_time = time.time() - start_time
    best_value = problem.evaluate(solution)
    
    return {
        'algorithm': 'Branch & Bound',
        'problem_type': problem_type,
        'best_solution': solution,
        'best_value': abs(best_value) if best_value != float('-inf') else 0,
        'execution_time': execution_time,
        'iterations': nodes_explored,
        'nodes_explored': nodes_explored,
        'nodes_pruned': pruned,
        'convergence_data': [abs(best_value) if best_value != float('-inf') else 0],
        'time_data': [execution_time]
    }

# Problem instance creation
def _create_problem_instance(problem_data: Dict[str, Any]) -> Problem:
    """Create appropriate problem instance based on data"""
    problem_type = problem_data.get('problem_type')
    
    if problem_type == 'tsp':
        # Generate random cities or use provided coordinates
        num_cities = problem_data.get('num_cities', 10)
        if 'cities' in problem_data:
            cities = problem_data['cities']
        else:
            cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(num_cities)]
        return TSPProblem(cities)
    
    elif problem_type == 'knapsack':
        # Generate random items or use provided items
        num_items = problem_data.get('num_items', 20)
        capacity = problem_data.get('capacity', 50)
        if 'items' in problem_data:
            items = problem_data['items']
        else:
            items = [(random.randint(1, 20), random.randint(1, 50)) for _ in range(num_items)]
        return KnapsackProblem(items, capacity)
    
    elif problem_type == 'graph_matching':
        # Generate random graph or use provided graph
        num_nodes = problem_data.get('num_nodes', 10)
        if 'graph' in problem_data:
            graph = problem_data['graph']
        else:
            graph = {}
            for i in range(num_nodes):
                graph[i] = {}
                for j in range(i+1, num_nodes):
                    if random.random() < 0.5:  # 50% edge probability
                        weight = random.uniform(1, 10)
                        graph[i][j] = weight
                        if j not in graph:
                            graph[j] = {}
                        graph[j][i] = weight
        return GraphMatchingProblem(graph)
    
    else:
        raise ValueError(f"Unknown problem type: {problem_type}")

# Greedy implementations
def _greedy_tsp(problem: TSPProblem) -> List[int]:
    """Nearest neighbor greedy for TSP"""
    unvisited = set(range(1, problem.n))
    tour = [0]  # Start from city 0
    current = 0
    
    while unvisited:
        nearest = min(unvisited, key=lambda city: problem.distance_matrix[current][city])
        tour.append(nearest)
        unvisited.remove(nearest)
        current = nearest
    
    return tour

def _greedy_knapsack(problem: KnapsackProblem) -> List[int]:
    """Value-to-weight ratio greedy for knapsack"""
    # Calculate value-to-weight ratios
    ratios = [(i, problem.items[i][1] / problem.items[i][0]) for i in range(problem.n)]
    ratios.sort(key=lambda x: x[1], reverse=True)
    
    solution = [0] * problem.n
    current_weight = 0
    
    for i, ratio in ratios:
        weight, value = problem.items[i]
        if current_weight + weight <= problem.capacity:
            solution[i] = 1
            current_weight += weight
    
    return solution

def _greedy_matching(problem: GraphMatchingProblem) -> List[Tuple[int, int]]:
    """Maximum weight greedy for graph matching"""
    edges = []
    for u in problem.graph:
        for v in problem.graph[u]:
            if u < v:  # Avoid duplicates
                edges.append((u, v, problem.graph[u][v]))
    
    edges.sort(key=lambda x: x[2], reverse=True)  # Sort by weight descending
    
    matching = []
    used_nodes = set()
    
    for u, v, weight in edges:
        if u not in used_nodes and v not in used_nodes:
            matching.append((u, v))
            used_nodes.add(u)
            used_nodes.add(v)
    
    return matching

# Divide & Conquer implementations
def _divide_conquer_tsp(problem: TSPProblem) -> List[int]:
    """Divide and conquer TSP (simplified recursive approach)"""
    if problem.n <= 3:
        return list(range(problem.n))
    
    # Divide cities into two groups
    mid = problem.n // 2
    left_cities = list(range(mid))
    right_cities = list(range(mid, problem.n))
    
    # Create sub-problems
    left_coords = [problem.cities[i] for i in left_cities]
    right_coords = [problem.cities[i] for i in right_cities]
    
    left_problem = TSPProblem(left_coords)
    right_problem = TSPProblem(right_coords)
    
    # Solve sub-problems
    left_tour = _divide_conquer_tsp(left_problem)
    right_tour = _divide_conquer_tsp(right_problem)
    
    # Merge solutions (simplified - connect best points)
    merged_tour = [left_cities[i] for i in left_tour] + [right_cities[i] for i in right_tour]
    return merged_tour

def _divide_conquer_knapsack(problem: KnapsackProblem) -> List[int]:
    """Divide and conquer knapsack (recursive splitting)"""
    if problem.n <= 2:
        return _greedy_knapsack(problem)
    
    mid = problem.n // 2
    
    # Split items
    left_items = problem.items[:mid]
    right_items = problem.items[mid:]
    
    # Try different capacity splits
    best_solution = [0] * problem.n
    best_value = float('-inf')
    
    for left_capacity in range(problem.capacity + 1):
        right_capacity = problem.capacity - left_capacity
        
        left_problem = KnapsackProblem(left_items, left_capacity)
        right_problem = KnapsackProblem(right_items, right_capacity)
        
        left_solution = _divide_conquer_knapsack(left_problem)
        right_solution = _divide_conquer_knapsack(right_problem)
        
        combined_solution = left_solution + right_solution
        value = problem.evaluate(combined_solution)
        
        if value > best_value:
            best_value = value
            best_solution = combined_solution
    
    return best_solution

def _divide_conquer_matching(problem: GraphMatchingProblem) -> List[Tuple[int, int]]:
    """Divide and conquer matching (partition nodes)"""
    if problem.n <= 4:
        return _greedy_matching(problem)
    
    mid = problem.n // 2
    left_nodes = problem.nodes[:mid]
    right_nodes = problem.nodes[mid:]
    
    # Create subgraphs
    left_graph = {u: {v: w for v, w in problem.graph.get(u, {}).items() if v in left_nodes} 
                  for u in left_nodes}
    right_graph = {u: {v: w for v, w in problem.graph.get(u, {}).items() if v in right_nodes} 
                   for u in right_nodes}
    
    left_problem = GraphMatchingProblem(left_graph)
    right_problem = GraphMatchingProblem(right_graph)
    
    left_matching = _divide_conquer_matching(left_problem)
    right_matching = _divide_conquer_matching(right_problem)
    
    return left_matching + right_matching

# Dynamic Programming implementations
def _dp_tsp(problem: TSPProblem) -> Tuple[List[int], int]:
    """Dynamic Programming TSP using Held-Karp algorithm (simplified)"""
    n = problem.n
    if n > 15:  # Limit DP to reasonable size
        return _greedy_tsp(problem), n
    
    # DP table: dp[mask][i] = minimum cost to visit cities in mask ending at i
    dp = {}
    parent = {}
    
    # Base case: start from city 0
    for i in range(1, n):
        dp[(1 << i) | 1, i] = problem.distance_matrix[0][i]
        parent[(1 << i) | 1, i] = 0
    
    # Fill DP table
    for mask in range(1, 1 << n):
        for i in range(n):
            if not (mask & (1 << i)):
                continue
            
            prev_mask = mask ^ (1 << i)
            if prev_mask == 0:
                continue
            
            min_cost = float('inf')
            min_prev = -1
            
            for j in range(n):
                if i == j or not (prev_mask & (1 << j)):
                    continue
                
                if (prev_mask, j) in dp:
                    cost = dp[(prev_mask, j)] + problem.distance_matrix[j][i]
                    if cost < min_cost:
                        min_cost = cost
                        min_prev = j
            
            if min_prev != -1:
                dp[(mask, i)] = min_cost
                parent[(mask, i)] = min_prev
    
    # Find optimal tour
    final_mask = (1 << n) - 1
    min_cost = float('inf')
    last_city = -1
    
    for i in range(1, n):
        if (final_mask, i) in dp:
            cost = dp[(final_mask, i)] + problem.distance_matrix[i][0]
            if cost < min_cost:
                min_cost = cost
                last_city = i
    
    # Reconstruct path
    if last_city == -1:
        return _greedy_tsp(problem), len(dp)
    
    tour = []
    mask = final_mask
    current = last_city
    
    while current != -1:
        tour.append(current)
        if (mask, current) not in parent:
            break
        next_city = parent[(mask, current)]
        mask ^= (1 << current)
        current = next_city
    
    tour.reverse()
    return tour, len(dp)

def _dp_knapsack(problem: KnapsackProblem) -> Tuple[List[int], int]:
    """Dynamic Programming knapsack solution"""
    n = problem.n
    capacity = problem.capacity
    
    # DP table
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # Fill DP table
    for i in range(1, n + 1):
        weight, value = problem.items[i-1]
        for w in range(capacity + 1):
            # Don't take item i
            dp[i][w] = dp[i-1][w]
            
            # Take item i if possible
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-weight] + value)
    
    # Reconstruct solution
    solution = [0] * n
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            solution[i-1] = 1
            w -= problem.items[i-1][0]
    
    return solution, n * capacity

def _dp_matching(problem: GraphMatchingProblem) -> Tuple[List[Tuple[int, int]], int]:
    """DP for maximum weight matching (simplified)"""
    # For small graphs, use DP on subsets
    n = problem.n
    if n > 12:  # Limit size
        return _greedy_matching(problem), n
    
    # DP on node subsets
    dp = {}
    dp[0] = (0, [])  # (weight, matching)
    
    for mask in range(1 << n):
        if mask not in dp:
            continue
        
        current_weight, current_matching = dp[mask]
        
        # Try adding each possible edge
        for u in range(n):
            if mask & (1 << u):
                continue
            for v in range(u + 1, n):
                if mask & (1 << v):
                    continue
                
                if v in problem.graph.get(u, {}):
                    new_mask = mask | (1 << u) | (1 << v)
                    edge_weight = problem.graph[u][v]
                    new_weight = current_weight + edge_weight
                    new_matching = current_matching + [(u, v)]
                    
                    if new_mask not in dp or dp[new_mask][0] < new_weight:
                        dp[new_mask] = (new_weight, new_matching)
    
    # Find best matching
    best_weight = 0
    best_matching = []
    for mask in dp:
        weight, matching = dp[mask]
        if weight > best_weight:
            best_weight = weight
            best_matching = matching
    
    return best_matching, len(dp)

# Backtracking implementations
def _backtrack_tsp(problem: TSPProblem, max_time: float) -> Tuple[List[int], int]:
    """Backtracking TSP with time limit"""
    start_time = time.time()
    best_tour = list(range(problem.n))
    best_distance = problem.evaluate(best_tour)
    nodes_explored = 0
    
    def backtrack(current_tour, visited, current_distance):
        nonlocal best_tour, best_distance, nodes_explored
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if len(current_tour) == problem.n:
            # Complete tour
            total_distance = current_distance + problem.distance_matrix[current_tour[-1]][current_tour[0]]
            if total_distance < best_distance:
                best_distance = total_distance
                best_tour = current_tour.copy()
            return
        
        # Pruning: if current distance already exceeds best, backtrack
        if current_distance >= best_distance:
            return
        
        current_city = current_tour[-1]
        for next_city in range(problem.n):
            if next_city not in visited:
                new_distance = current_distance + problem.distance_matrix[current_city][next_city]
                current_tour.append(next_city)
                visited.add(next_city)
                
                backtrack(current_tour, visited, new_distance)
                
                current_tour.pop()
                visited.remove(next_city)
    
    # Start backtracking from city 0
    backtrack([0], {0}, 0)
    return best_tour, nodes_explored

def _backtrack_knapsack(problem: KnapsackProblem, max_time: float) -> Tuple[List[int], int]:
    """Backtracking knapsack with time limit"""
    start_time = time.time()
    best_solution = [0] * problem.n
    best_value = float('-inf')
    nodes_explored = 0
    
    def backtrack(index, current_solution, current_weight, current_value):
        nonlocal best_solution, best_value, nodes_explored
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if index == problem.n:
            if current_value > best_value:
                best_value = current_value
                best_solution = current_solution.copy()
            return
        
        # Pruning: estimate upper bound
        remaining_value = sum(problem.items[i][1] for i in range(index, problem.n))
        if current_value + remaining_value <= best_value:
            return
        
        # Don't take current item
        backtrack(index + 1, current_solution, current_weight, current_value)
        
        # Take current item if possible
        weight, value = problem.items[index]
        if current_weight + weight <= problem.capacity:
            current_solution[index] = 1
            backtrack(index + 1, current_solution, current_weight + weight, current_value + value)
            current_solution[index] = 0
    
    backtrack(0, [0] * problem.n, 0, 0)
    return best_solution, nodes_explored

def _backtrack_matching(problem: GraphMatchingProblem, max_time: float) -> Tuple[List[Tuple[int, int]], int]:
    """Backtracking maximum weight matching"""
    start_time = time.time()
    best_matching = []
    best_weight = 0
    nodes_explored = 0
    
    edges = []
    for u in problem.graph:
        for v in problem.graph[u]:
            if u < v:
                edges.append((u, v, problem.graph[u][v]))
    edges.sort(key=lambda x: x[2], reverse=True)
    
    def backtrack(edge_index, current_matching, used_nodes, current_weight):
        nonlocal best_matching, best_weight, nodes_explored
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if current_weight > best_weight:
            best_weight = current_weight
            best_matching = current_matching.copy()
        
        if edge_index >= len(edges):
            return
        
        # Try not taking current edge
        backtrack(edge_index + 1, current_matching, used_nodes, current_weight)
        
        # Try taking current edge if possible
        u, v, weight = edges[edge_index]
        if u not in used_nodes and v not in used_nodes:
            current_matching.append((u, v))
            used_nodes.add(u)
            used_nodes.add(v)
            
            backtrack(edge_index + 1, current_matching, used_nodes, current_weight + weight)
            
            current_matching.pop()
            used_nodes.remove(u)
            used_nodes.remove(v)
    
    backtrack(0, [], set(), 0)
    return best_matching, nodes_explored

# Branch & Bound implementations
def _branch_bound_tsp(problem: TSPProblem, max_time: float) -> Tuple[List[int], int, int]:
    """Branch and bound TSP with lower bound pruning"""
    start_time = time.time()
    best_tour = list(range(problem.n))
    best_distance = problem.evaluate(best_tour)
    nodes_explored = 0
    nodes_pruned = 0
    
    def lower_bound(partial_tour, unvisited):
        """Calculate lower bound using minimum spanning tree"""
        if not unvisited:
            return 0
        
        # Simple lower bound: sum of minimum edges
        bound = 0
        for city in unvisited:
            min_edge = min(problem.distance_matrix[city][other] 
                          for other in unvisited if other != city)
            bound += min_edge
        
        return bound
    
    def branch_bound(current_tour, unvisited, current_distance):
        nonlocal best_tour, best_distance, nodes_explored, nodes_pruned
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if not unvisited:
            # Complete tour
            total_distance = current_distance + problem.distance_matrix[current_tour[-1]][current_tour[0]]
            if total_distance < best_distance:
                best_distance = total_distance
                best_tour = current_tour.copy()
            return
        
        # Calculate lower bound
        lb = current_distance + lower_bound(current_tour, unvisited)
        if lb >= best_distance:
            nodes_pruned += 1
            return
        
        current_city = current_tour[-1]
        for next_city in sorted(unvisited, 
                               key=lambda x: problem.distance_matrix[current_city][x]):
            new_distance = current_distance + problem.distance_matrix[current_city][next_city]
            
            current_tour.append(next_city)
            new_unvisited = unvisited - {next_city}
            
            branch_bound(current_tour, new_unvisited, new_distance)
            
            current_tour.pop()
    
    unvisited = set(range(1, problem.n))
    branch_bound([0], unvisited, 0)
    return best_tour, nodes_explored, nodes_pruned

def _branch_bound_knapsack(problem: KnapsackProblem, max_time: float) -> Tuple[List[int], int, int]:
    """Branch and bound knapsack with fractional upper bound"""
    start_time = time.time()
    best_solution = [0] * problem.n
    best_value = 0
    nodes_explored = 0
    nodes_pruned = 0
    
    # Sort items by value-to-weight ratio
    items_with_ratio = [(i, problem.items[i][1] / problem.items[i][0]) 
                        for i in range(problem.n)]
    items_with_ratio.sort(key=lambda x: x[1], reverse=True)
    
    def upper_bound(index, current_weight, current_value):
        """Calculate fractional upper bound"""
        if index >= problem.n:
            return current_value
        
        bound = current_value
        remaining_capacity = problem.capacity - current_weight
        
        for i in range(index, problem.n):
            item_index, ratio = items_with_ratio[i]
            weight, value = problem.items[item_index]
            
            if weight <= remaining_capacity:
                bound += value
                remaining_capacity -= weight
            else:
                bound += (remaining_capacity / weight) * value
                break
        
        return bound
    
    def branch_bound(index, current_solution, current_weight, current_value):
        nonlocal best_solution, best_value, nodes_explored, nodes_pruned
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if index >= problem.n:
            if current_value > best_value:
                best_value = current_value
                best_solution = current_solution.copy()
            return
        
        # Calculate upper bound
        ub = upper_bound(index, current_weight, current_value)
        if ub <= best_value:
            nodes_pruned += 1
            return
        
        item_index, ratio = items_with_ratio[index]
        weight, value = problem.items[item_index]
        
        # Don't take item
        branch_bound(index + 1, current_solution, current_weight, current_value)
        
        # Take item if possible
        if current_weight + weight <= problem.capacity:
            current_solution[item_index] = 1
            branch_bound(index + 1, current_solution, current_weight + weight, current_value + value)
            current_solution[item_index] = 0
    
    solution_template = [0] * problem.n
    branch_bound(0, solution_template, 0, 0)
    return best_solution, nodes_explored, nodes_pruned

def _branch_bound_matching(problem: GraphMatchingProblem, max_time: float) -> Tuple[List[Tuple[int, int]], int, int]:
    """Branch and bound maximum weight matching"""
    start_time = time.time()
    best_matching = []
    best_weight = 0
    nodes_explored = 0
    nodes_pruned = 0
    
    edges = []
    for u in problem.graph:
        for v in problem.graph[u]:
            if u < v:
                edges.append((u, v, problem.graph[u][v]))
    edges.sort(key=lambda x: x[2], reverse=True)
    
    def upper_bound(edge_index, used_nodes, current_weight):
        """Upper bound using remaining edges"""
        bound = current_weight
        available_nodes = set(problem.nodes) - used_nodes
        
        for i in range(edge_index, len(edges)):
            u, v, weight = edges[i]
            if u in available_nodes and v in available_nodes:
                bound += weight
                available_nodes.remove(u)
                available_nodes.remove(v)
        
        return bound
    
    def branch_bound(edge_index, current_matching, used_nodes, current_weight):
        nonlocal best_matching, best_weight, nodes_explored, nodes_pruned
        
        if time.time() - start_time > max_time:
            return
        
        nodes_explored += 1
        
        if current_weight > best_weight:
            best_weight = current_weight
            best_matching = current_matching.copy()
        
        if edge_index >= len(edges):
            return
        
        # Calculate upper bound
        ub = upper_bound(edge_index, used_nodes, current_weight)
        if ub <= best_weight:
            nodes_pruned += 1
            return
        
        # Try not taking current edge
        branch_bound(edge_index + 1, current_matching, used_nodes, current_weight)
        
        # Try taking current edge if possible
        u, v, weight = edges[edge_index]
        if u not in used_nodes and v not in used_nodes:
            current_matching.append((u, v))
            new_used = used_nodes | {u, v}
            
            branch_bound(edge_index + 1, current_matching, new_used, current_weight + weight)
            
            current_matching.pop()
    
    branch_bound(0, [], set(), 0)
    return best_matching, nodes_explored, nodes_pruned

# Utility functions
def evaluate_fitness(solution: List[float], objective_function: str) -> float:
    """
    Evaluate fitness of a solution based on the objective function
    """
    # Placeholder - would implement actual objective functions
    return sum(x**2 for x in solution)

def generate_random_solution(dimensions: int, bounds: List[tuple]) -> List[float]:
    """
    Generate a random solution within given bounds
    """
    return [random.uniform(bound[0], bound[1]) for bound in bounds]