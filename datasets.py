# Sample datasets for testing combinatorial optimization algorithms

import json
import random
from typing import Dict, List, Tuple

def generate_tsp_dataset(num_cities: int, seed: int = 42) -> Dict:
    """Generate a random TSP dataset"""
    random.seed(seed)
    cities = []
    for i in range(num_cities):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        cities.append((x, y))
    
    return {
        'problem_type': 'tsp',
        'num_cities': num_cities,
        'cities': cities,
        'description': f'Random TSP instance with {num_cities} cities'
    }

def generate_knapsack_dataset(num_items: int, capacity: int, seed: int = 42) -> Dict:
    """Generate a random knapsack dataset"""
    random.seed(seed)
    items = []
    for i in range(num_items):
        weight = random.randint(1, capacity // 3)
        value = random.randint(1, 100)
        items.append((weight, value))
    
    return {
        'problem_type': 'knapsack',
        'num_items': num_items,
        'capacity': capacity,
        'items': items,
        'description': f'Random knapsack instance with {num_items} items, capacity {capacity}'
    }

def generate_graph_matching_dataset(num_nodes: int, edge_probability: float = 0.6, seed: int = 42) -> Dict:
    """Generate a random graph matching dataset"""
    random.seed(seed)
    graph = {}
    
    for i in range(num_nodes):
        graph[i] = {}
        for j in range(i + 1, num_nodes):
            if random.random() < edge_probability:
                weight = random.uniform(1, 10)
                graph[i][j] = weight
                if j not in graph:
                    graph[j] = {}
                graph[j][i] = weight
    
    return {
        'problem_type': 'graph_matching',
        'num_nodes': num_nodes,
        'graph': graph,
        'description': f'Random graph with {num_nodes} nodes, {edge_probability*100}% edge probability'
    }

# Create benchmark datasets
BENCHMARK_DATASETS = {
    'small_tsp': generate_tsp_dataset(8, 42),
    'medium_tsp': generate_tsp_dataset(12, 42),
    'small_knapsack': generate_knapsack_dataset(10, 30, 42),
    'medium_knapsack': generate_knapsack_dataset(20, 50, 42),
    'small_graph': generate_graph_matching_dataset(6, 0.7, 42),
    'medium_graph': generate_graph_matching_dataset(10, 0.6, 42)
}

def save_datasets():
    """Save benchmark datasets to JSON file"""
    with open('benchmark_datasets.json', 'w') as f:
        json.dump(BENCHMARK_DATASETS, f, indent=2)

def load_datasets() -> Dict:
    """Load benchmark datasets from JSON file"""
    try:
        with open('benchmark_datasets.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        save_datasets()
        return BENCHMARK_DATASETS

if __name__ == '__main__':
    save_datasets()
    print("Benchmark datasets saved to benchmark_datasets.json")
    
    # Print dataset summaries
    for name, dataset in BENCHMARK_DATASETS.items():
        print(f"\n{name}: {dataset['description']}")