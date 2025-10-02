# Flask Backend: Defines API and runs the server

from flask import Flask, request, jsonify, render_template
from solvers import *

app = Flask(__name__)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

@app.route('/api/solve', methods=['POST'])
def solve_optimization():
    """API endpoint to solve optimization problems"""
    try:
        data = request.get_json()
        algorithm = data.get('algorithm')
        problem_data = data.get('problem_data')
        
        # Route to appropriate solver based on algorithm
        if algorithm == 'greedy':
            result = greedy_algorithm(problem_data)
        elif algorithm == 'divide_conquer':
            result = divide_conquer_algorithm(problem_data)
        elif algorithm == 'dynamic_programming':
            result = dynamic_programming_algorithm(problem_data)
        elif algorithm == 'backtracking':
            result = backtracking_algorithm(problem_data)
        elif algorithm == 'branch_bound':
            result = branch_bound_algorithm(problem_data)
        else:
            return jsonify({'error': 'Unknown algorithm'}), 400
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/algorithms', methods=['GET'])
def get_algorithms():
    """Get list of available optimization algorithms"""
    algorithms = [
        {'id': 'greedy', 'name': 'Greedy Algorithm'},
        {'id': 'divide_conquer', 'name': 'Divide & Conquer'},
        {'id': 'dynamic_programming', 'name': 'Dynamic Programming'},
        {'id': 'backtracking', 'name': 'Backtracking Search'},
        {'id': 'branch_bound', 'name': 'Branch & Bound'}
    ]
    return jsonify(algorithms)

@app.route('/api/problems', methods=['GET'])
def get_problems():
    """Get list of available combinatorial optimization problems"""
    problems = [
        {'id': 'tsp', 'name': 'Traveling Salesman Problem (TSP)'},
        {'id': 'knapsack', 'name': '0/1 Knapsack Problem'},
        {'id': 'graph_matching', 'name': 'Maximum Weight Graph Matching'}
    ]
    return jsonify(problems)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)