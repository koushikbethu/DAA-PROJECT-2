# Combinatorial Optimization Compendium

A unified framework for solving combinatorial optimization problems using five fundamental algorithmic approaches: Greedy heuristics, Divide & Conquer, Dynamic Programming with memoization, Backtracking search, and Branch & Bound pruning.

## 🎯 Project Overview

This project implements and compares classical algorithmic approaches for solving three fundamental combinatorial optimization problems:

- **Traveling Salesman Problem (TSP)**: Find the shortest route visiting all cities exactly once
- **0/1 Knapsack Problem**: Maximize value while staying within weight capacity  
- **Maximum Weight Graph Matching**: Find optimal matching with maximum total edge weight

## 🚀 Algorithmic Approaches

### 1. Greedy Algorithm
- **Strategy**: Makes locally optimal choices at each step
- **Performance**: Fast execution, may not find global optimum
- **Implementation**: Nearest neighbor for TSP, value-to-weight ratio for knapsack, maximum weight edges for matching

### 2. Divide & Conquer
- **Strategy**: Recursively breaks problems into smaller subproblems
- **Performance**: Efficient for problems with optimal substructure
- **Implementation**: Spatial partitioning for TSP, capacity splitting for knapsack, graph partitioning for matching

### 3. Dynamic Programming
- **Strategy**: Solves subproblems and stores results to avoid recomputation
- **Performance**: Guarantees optimal solutions, exponential space complexity
- **Implementation**: Held-Karp algorithm for TSP, standard DP table for knapsack, subset enumeration for matching

### 4. Backtracking Search
- **Strategy**: Systematically explores solution space with pruning
- **Performance**: Complete search with intelligent backtracking
- **Implementation**: Branch exploration with feasibility checking and upper bound pruning

### 5. Branch & Bound
- **Strategy**: Uses bounds to prune infeasible branches early
- **Performance**: Optimal solutions with significant pruning
- **Implementation**: Lower bounds for TSP, fractional relaxation for knapsack, greedy bounds for matching

## 📊 Performance Metrics

Each algorithm implementation tracks:
- **Solution Quality**: Objective function value
- **Execution Time**: Wall-clock time in milliseconds
- **Space Complexity**: Memory usage (states/nodes stored)
- **Search Efficiency**: Nodes explored vs. nodes pruned
- **Convergence**: Solution improvement over iterations

## 🏗️ Project Structure

```
opti-compendium/
├── app.py                      # Flask web server and API endpoints
├── solvers.py                  # Core optimization algorithms implementation
├── datasets.py                 # Benchmark dataset generation
├── benchmark_datasets.json     # Pre-generated test instances
├── templates/
│   └── index.html              # Web interface HTML
└── static/
    └── script.js               # Frontend JavaScript for interactions
```

## 🛠️ Installation & Usage

### Prerequisites
```bash
pip install flask numpy
```

### Running the Application
```bash
python app.py
```

Access the web interface at: http://localhost:5000

### Using the Framework

1. **Select Algorithm**: Choose from Greedy, Divide & Conquer, Dynamic Programming, Backtracking, or Branch & Bound
2. **Select Problem**: Choose TSP, Knapsack, or Graph Matching
3. **Configure Parameters**: Set problem size and time limits
4. **Run Optimization**: Compare results across different approaches

## 📈 Algorithm Comparison Features

### Performance Analysis
- **Time Complexity**: Empirical execution time measurement
- **Space Complexity**: Memory usage tracking
- **Solution Quality**: Objective function value comparison
- **Scalability**: Performance across different problem sizes

### Real-World Applicability
- **TSP**: Route optimization, circuit board drilling, DNA sequencing
- **Knapsack**: Resource allocation, portfolio optimization, scheduling
- **Graph Matching**: Assignment problems, network flows, bipartite matching

## 🔬 Research Applications

This framework enables:
- **Algorithm Benchmarking**: Compare approaches on standardized datasets
- **Educational Demonstrations**: Visualize algorithmic behavior and trade-offs
- **Performance Profiling**: Identify bottlenecks and optimization opportunities
- **Hybrid Approach Development**: Combine strengths of different methods

## 📊 Benchmark Datasets

The framework includes pre-generated benchmark instances:
- Small instances (8-10 elements) for algorithm verification
- Medium instances (12-20 elements) for performance comparison
- Configurable random generation for custom testing

## 🚀 Future Extensions

Potential enhancements:
- **Additional Problems**: Set cover, graph coloring, vehicle routing
- **Metaheuristics**: Genetic algorithms, simulated annealing, tabu search
- **Parallel Processing**: Multi-threaded implementations
- **Visualization**: Real-time algorithm progress and solution visualization
- **Dataset Import**: Support for standard benchmark formats (TSPLIB, OR-Library)

## 📝 Technical Implementation Details

### Problem Representation
- **Modular Design**: Abstract `Problem` base class for extensibility
- **Standardized Interface**: Consistent evaluation and neighbor generation
- **Efficient Data Structures**: Optimized for each problem type

### Algorithm Framework
- **Unified Results**: Standardized `OptimizationResult` structure
- **Time Management**: Configurable time limits for fair comparison
- **Memory Tracking**: Resource usage monitoring
- **Error Handling**: Robust exception management

### Web Interface
- **Responsive Design**: Mobile-friendly optimization interface
- **Real-time Updates**: Live progress indication during optimization
- **Result Visualization**: Comprehensive performance metrics display
- **Parameter Validation**: Input validation and constraint checking

This framework provides a comprehensive platform for understanding, implementing, and comparing fundamental approaches to combinatorial optimization, making it valuable for both educational and research purposes.