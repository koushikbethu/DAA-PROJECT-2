// Frontend JavaScript: Handles UI interactions and API communication

class OptimizationApp {
    constructor() {
        this.algorithms = {};
        this.problems = {};
        this.currentAlgorithm = null;
        this.currentProblem = null;
        this.currentChart = null;
        this.resultsHistory = [];
        this.init();
    }

    async init() {
        this.setupEventListeners();
        await this.loadAlgorithms();
        await this.loadProblems();
    }

    setupEventListeners() {
        const algorithmSelect = document.getElementById('algorithm-select');
        const problemSelect = document.getElementById('problem-select');
        const solveBtn = document.getElementById('solve-btn');
        const clearBtn = document.getElementById('clear-results-btn');

        algorithmSelect.addEventListener('change', (e) => {
            this.selectAlgorithm(e.target.value);
        });

        problemSelect.addEventListener('change', (e) => {
            this.selectProblem(e.target.value);
        });

        solveBtn.addEventListener('click', () => {
            this.runOptimization();
        });

        clearBtn.addEventListener('click', () => {
            this.clearResults();
        });
    }

    async loadAlgorithms() {
        try {
            const response = await fetch('/api/algorithms');
            const algorithms = await response.json();
            
            algorithms.forEach(algo => {
                this.algorithms[algo.id] = algo;
            });
        } catch (error) {
            console.error('Failed to load algorithms:', error);
        }
    }

    async loadProblems() {
        try {
            const response = await fetch('/api/problems');
            const problems = await response.json();
            
            const problemSelect = document.getElementById('problem-select');
            problems.forEach(problem => {
                this.problems[problem.id] = problem;
                const option = document.createElement('option');
                option.value = problem.id;
                option.textContent = problem.name;
                problemSelect.appendChild(option);
            });
        } catch (error) {
            console.error('Failed to load problems:', error);
        }
    }

    selectAlgorithm(algorithmId) {
        if (!algorithmId) {
            this.hideAlgorithmInfo();
            this.currentAlgorithm = null;
            this.checkCanSolve();
            return;
        }

        this.currentAlgorithm = algorithmId;
        this.showAlgorithmInfo(algorithmId);
        this.checkCanSolve();
    }

    selectProblem(problemId) {
        if (!problemId) {
            this.hideProblemInfo();
            this.currentProblem = null;
            this.checkCanSolve();
            return;
        }

        this.currentProblem = problemId;
        this.showProblemInfo(problemId);
        this.showParameters(problemId);
        this.checkCanSolve();
    }

    showAlgorithmInfo(algorithmId) {
        const infoDiv = document.getElementById('algorithm-info');
        const titleEl = document.getElementById('algorithm-title');
        const descEl = document.getElementById('algorithm-description');

        const descriptions = {
            'greedy': 'Greedy algorithms make locally optimal choices at each step, hoping to find a global optimum. Fast but may not always find the best solution.',
            'divide_conquer': 'Divide & Conquer breaks problems into smaller subproblems, solves them recursively, and combines results. Efficient for problems with optimal substructure.',
            'dynamic_programming': 'Dynamic Programming solves complex problems by breaking them down into simpler subproblems and storing results to avoid redundant calculations.',
            'backtracking': 'Backtracking systematically explores all possible solutions, abandoning partial solutions that cannot lead to valid complete solutions.',
            'branch_bound': 'Branch & Bound uses intelligent pruning to eliminate branches of the search tree that cannot contain optimal solutions, reducing the search space.'
        };

        titleEl.textContent = this.algorithms[algorithmId].name;
        descEl.textContent = descriptions[algorithmId] || 'No description available.';
        infoDiv.style.display = 'block';
    }

    hideAlgorithmInfo() {
        document.getElementById('algorithm-info').style.display = 'none';
    }

    showProblemInfo(problemId) {
        const infoDiv = document.getElementById('problem-info');
        const titleEl = document.getElementById('problem-title');
        const descEl = document.getElementById('problem-description');

        const descriptions = {
            'tsp': 'Find the shortest possible route that visits each city exactly once and returns to the starting city. A classic NP-hard optimization problem.',
            'knapsack': 'Select items to maximize value while staying within weight capacity. Each item can be taken at most once (0/1 constraint).',
            'graph_matching': 'Find a maximum weight matching in a graph where no two edges share a common vertex. Important in assignment and scheduling problems.'
        };

        titleEl.textContent = this.problems[problemId].name;
        descEl.textContent = descriptions[problemId] || 'No description available.';
        infoDiv.style.display = 'block';
    }

    hideProblemInfo() {
        const problemInfo = document.getElementById('problem-info');
        if (problemInfo) {
            problemInfo.style.display = 'none';
        }
    }

    showParameters(problemId) {
        const container = document.getElementById('parameters-container');
        const parameters = this.getParametersForProblem(problemId);

        container.innerHTML = '<div class="parameter-grid"></div>';
        const grid = container.querySelector('.parameter-grid');

        parameters.forEach(param => {
            const paramDiv = document.createElement('div');
            paramDiv.className = 'form-group';
            
            paramDiv.innerHTML = `
                <label for="${param.id}">${param.label}:</label>
                <input 
                    type="${param.type}" 
                    id="${param.id}" 
                    value="${param.default}"
                    min="${param.min || ''}"
                    max="${param.max || ''}"
                    step="${param.step || ''}"
                />
            `;
            
            grid.appendChild(paramDiv);
        });
    }

    hideParameters() {
        const container = document.getElementById('parameters-container');
        container.innerHTML = `
            <p style="color: #666; text-align: center; padding: 20px;">
                Select a problem to configure its parameters.
            </p>
        `;
    }

    getParametersForProblem(problemId) {
        const parameterSets = {
            'tsp': [
                { id: 'num_cities', label: 'Number of Cities', type: 'number', default: 10, min: 3, max: 20 },
                { id: 'max_time', label: 'Max Time (seconds)', type: 'number', default: 5.0, min: 1.0, max: 30.0, step: 0.5 }
            ],
            'knapsack': [
                { id: 'num_items', label: 'Number of Items', type: 'number', default: 15, min: 5, max: 30 },
                { id: 'capacity', label: 'Knapsack Capacity', type: 'number', default: 50, min: 10, max: 200 },
                { id: 'max_time', label: 'Max Time (seconds)', type: 'number', default: 5.0, min: 1.0, max: 30.0, step: 0.5 }
            ],
            'graph_matching': [
                { id: 'num_nodes', label: 'Number of Nodes', type: 'number', default: 8, min: 4, max: 16 },
                { id: 'max_time', label: 'Max Time (seconds)', type: 'number', default: 5.0, min: 1.0, max: 30.0, step: 0.5 }
            ]
        };

        return parameterSets[problemId] || [];
    }

    checkCanSolve() {
        const solveBtn = document.getElementById('solve-btn');
        solveBtn.disabled = !(this.currentAlgorithm && this.currentProblem);
    }

    collectParameters() {
        const parameters = this.getParametersForProblem(this.currentProblem);
        const problemData = { problem_type: this.currentProblem };

        parameters.forEach(param => {
            const input = document.getElementById(param.id);
            const value = param.type === 'number' ? parseFloat(input.value) : input.value;
            problemData[param.id] = value;
        });

        return problemData;
    }

    async runOptimization() {
        if (!this.currentAlgorithm || !this.currentProblem) return;

        const resultsCard = document.getElementById('results-card');
        const loading = document.getElementById('loading');
        const resultsContent = document.getElementById('results-content');

        // Show results card and loading state
        resultsCard.classList.add('show');
        loading.style.display = 'block';
        resultsContent.style.display = 'none';

        try {
            const problemData = this.collectParameters();
            
            const response = await fetch('/api/solve', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    algorithm: this.currentAlgorithm,
                    problem_data: problemData
                })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const result = await response.json();
            this.resultsHistory.push(result);
            this.displayResults(result);
            this.updateChart();

        } catch (error) {
            console.error('Optimization failed:', error);
            this.displayError(error.message);
        } finally {
            loading.style.display = 'none';
            resultsContent.style.display = 'block';
        }
    }

    displayResults(result) {
        const solutionInfo = document.getElementById('solution-info');
        
        let html = `
            <div class="algorithm-info">
                <h3>🎯 ${result.algorithm} - ${result.problem_type.toUpperCase()}</h3>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-top: 15px;">
                    <div>
                        <strong>Best Value:</strong><br>
                        <span style="font-size: 1.2em; color: #667eea;">${result.best_value.toFixed(6)}</span>
                    </div>
                    <div>
                        <strong>Execution Time:</strong><br>
                        <span style="color: #667eea;">${(result.execution_time * 1000).toFixed(2)} ms</span>
                    </div>
                    <div>
                        <strong>Nodes Explored:</strong><br>
                        <span style="color: #667eea;">${result.nodes_explored || 0}</span>
                    </div>
        `;

        if (result.memory_usage) {
            html += `
                    <div>
                        <strong>Memory Usage:</strong><br>
                        <span style="color: #667eea;">${result.memory_usage} states</span>
                    </div>
            `;
        }

        if (result.nodes_pruned) {
            html += `
                    <div>
                        <strong>Nodes Pruned:</strong><br>
                        <span style="color: #667eea;">${result.nodes_pruned}</span>
                    </div>
            `;
        }

        html += `
                </div>
                <div style="margin-top: 20px;">
                    <strong>Solution:</strong><br>
                    <div style="background: #f8f9fa; padding: 10px; border-radius: 5px; font-family: monospace; word-break: break-all; max-height: 200px; overflow-y: auto;">
                        ${JSON.stringify(result.best_solution, null, 2)}
                    </div>
                </div>
            </div>
        `;

        solutionInfo.innerHTML = html;
    }

    updateChart() {
        const ctx = document.getElementById('performance-chart').getContext('2d');
        
        // Destroy existing chart if it exists
        if (this.currentChart) {
            this.currentChart.destroy();
        }

        // Prepare data for the chart
        const algorithms = [...new Set(this.resultsHistory.map(r => r.algorithm))];
        const colors = [
            '#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe',
            '#00f2fe', '#43e97b', '#38f9d7', '#ffecd2', '#fcb69f'
        ];

        // Determine what to show based on available data
        let chartData, chartOptions;

        if (this.resultsHistory.length === 1) {
            // Single result - show detailed metrics
            const result = this.resultsHistory[0];
            chartData = {
                labels: ['Execution Time (ms)', 'Solution Quality', 'Nodes Explored'],
                datasets: [{
                    label: result.algorithm,
                    data: [
                        result.execution_time * 1000,
                        result.best_value,
                        result.nodes_explored || 0
                    ],
                    backgroundColor: [
                        colors[0] + '80',
                        colors[1] + '80',
                        colors[2] + '80'
                    ],
                    borderColor: [
                        colors[0],
                        colors[1],
                        colors[2]
                    ],
                    borderWidth: 2
                }]
            };

            chartOptions = {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: `${result.algorithm} Performance Metrics`,
                        font: { size: 16 }
                    },
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Value'
                        }
                    }
                }
            };
        } else {
            // Multiple results - show comparison
            chartData = {
                labels: ['Execution Time (ms)', 'Solution Quality', 'Nodes Explored'],
                datasets: algorithms.map((algo, index) => {
                    const results = this.resultsHistory.filter(r => r.algorithm === algo);
                    const avgTime = results.reduce((sum, r) => sum + r.execution_time, 0) / results.length;
                    const avgQuality = results.reduce((sum, r) => sum + r.best_value, 0) / results.length;
                    const avgNodes = results.reduce((sum, r) => sum + (r.nodes_explored || 0), 0) / results.length;

                    return {
                        label: algo,
                        data: [avgTime * 1000, avgQuality, avgNodes],
                        backgroundColor: colors[index % colors.length] + '80',
                        borderColor: colors[index % colors.length],
                        borderWidth: 2
                    };
                })
            };

            chartOptions = {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: 'Algorithm Performance Comparison',
                        font: { size: 16 }
                    },
                    legend: {
                        display: true,
                        position: 'top'
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Value'
                        }
                    }
                }
            };
        }

        this.currentChart = new Chart(ctx, {
            type: 'bar',
            data: chartData,
            options: chartOptions
        });
    }

    clearResults() {
        this.resultsHistory = [];
        if (this.currentChart) {
            this.currentChart.destroy();
            this.currentChart = null;
        }
        
        // Reset chart container
        const chartContainer = document.querySelector('.chart-container');
        chartContainer.innerHTML = '<canvas id="performance-chart" width="400" height="200"></canvas>';
    }

    displayError(errorMessage) {
        const solutionInfo = document.getElementById('solution-info');
        solutionInfo.innerHTML = `
            <div style="background: #fee; border: 1px solid #fcc; border-radius: 8px; padding: 20px; color: #c66;">
                <h3>❌ Error</h3>
                <p>${errorMessage}</p>
            </div>
        `;
    }
}

// Initialize the app when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new OptimizationApp();
});