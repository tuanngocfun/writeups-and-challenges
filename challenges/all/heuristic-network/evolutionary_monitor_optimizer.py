import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import time
import random
from tqdm import tqdm

# =============================================================================
# Problem and Evaluation Functions
# =============================================================================
class MonitorSelectionProblem:
    """
    Represents the Monitor Selection Problem (MSP), which is related to the
    Minimum Vertex Cover problem. The goal is to choose a minimal set of nodes
    (monitors) such that every edge is "covered" (at least one of its endpoints
    has a monitor).
    
    Fitness is computed as:
      fitness(x) = number_of_monitors(x) + penalty(x)
    where penalty is the weighted sum of uncovered edges.
    """
    def __init__(self, graph, weights=None):
        """
        Initialize the problem with a given NetworkX graph.
        
        Parameters:
        - graph: A NetworkX graph representing the network.
        - weights: (Optional) Dictionary with edge weights; if None, all weights are 1.
        """
        self.graph = graph
        self.num_nodes = len(graph.nodes())
        # Set edge weights
        if weights is None:
            self.weights = {edge: 1 for edge in graph.edges()}
        else:
            self.weights = weights

    def evaluate(self, solution):
        """
        Evaluate a solution candidate.
        
        Parameters:
        - solution: A binary NumPy array (1 = monitor placed; 0 = no monitor)
        
        Returns:
        - fitness: Integer fitness value (lower is better)
        """
        if len(solution) != self.num_nodes:
            raise ValueError(f"Solution length ({len(solution)}) does not match graph size ({self.num_nodes})")
        
        # Equation (1): Count monitors
        num_monitors = np.sum(solution)
        
        # Equation (2): Penalty for each uncovered edge
        penalty = 0
        for u, v in self.graph.edges():
            if solution[u] == 0 and solution[v] == 0:
                # Use weight if specified (default is 1)
                penalty += self.weights.get((u, v), 1)
        
        # Equation (3): Final fitness
        fitness = num_monitors + penalty
        return fitness

    def is_valid(self, solution):
        """
        Check if a solution covers every edge.
        
        Returns:
        - Boolean: True if every edge is covered; otherwise False.
        """
        for u, v in self.graph.edges():
            if solution[u] == 0 and solution[v] == 0:
                return False
        return True

    def get_coverage_stats(self, solution):
        """
        Calculate statistics about monitors and edge coverage.
        
        Returns:
        - Dictionary with total nodes, total edges, number of monitors, 
          number of covered edges, and normalized ratios.
        """
        total_nodes = self.num_nodes
        total_edges = len(self.graph.edges())
        active_monitors = np.sum(solution)
        
        covered_edges = 0
        for u, v in self.graph.edges():
            if solution[u] == 1 or solution[v] == 1:
                covered_edges += 1
                
        used_monitors_ratio = active_monitors / total_nodes
        covered_edges_ratio = covered_edges / total_edges
        
        return {
            'total_nodes': total_nodes,
            'total_edges': total_edges,
            'active_monitors': active_monitors,
            'covered_edges': covered_edges,
            'used_monitors_ratio': used_monitors_ratio,
            'covered_edges_ratio': covered_edges_ratio
        }

# =============================================================================
# Evolutionary Optimizer Class with LS and Population Injection
# =============================================================================
class EvolutionaryOptimizer:
    """
    Implements an evolutionary algorithm to solve the Monitor Selection Problem.
    Supports three strategies:
      1. Common EA
      2. Local Search augmented EA (LS EA)
      3. EA with both Local Search and Population Injection ((LS + PI) EA)
      
    An optional dynamic_update_func parameter enables adaptation for highly-dynamic
    networks (see slides 42-43).
    """
    def __init__(self, problem, 
                 population_size=108, 
                 tournament_size=4,
                 crossover_prob=0.5,
                 mutation_prob=0.069,
                 use_local_search=False,
                 ls_k=398,
                 use_population_injection=False,
                 pi_width=4,
                 pi_threshold=192.181,
                 pi_size=82):
        self.problem = problem
        self.population_size = population_size
        self.tournament_size = tournament_size
        self.crossover_prob = crossover_prob
        self.mutation_prob = mutation_prob
        
        # Local search parameters
        self.use_local_search = use_local_search
        self.ls_k = ls_k
        
        # Population injection parameters
        self.use_population_injection = use_population_injection
        self.pi_width = pi_width
        self.pi_threshold = pi_threshold
        self.pi_size = pi_size
        
        # Track best solution
        self.best_solution = None
        self.best_fitness = float('inf')
        
        # Diversity history (average pairwise Hamming distance)
        self.diversity_history = []

    def initialize_population(self):
        """Generate an initial random population of binary solutions."""
        population = []
        for _ in range(self.population_size):
            individual = np.random.randint(0, 2, size=self.problem.num_nodes)
            population.append(individual)
        return population

    def tournament_selection(self, population, fitnesses):
        """
        Perform tournament selection to choose parents.
        
        Parameters:
        - population: List of individuals
        - fitnesses: List of fitness values
        
        Returns:
        - List of selected individuals
        """
        # Add validation check to catch potential issues
        if len(population) != len(fitnesses):
            raise ValueError(f"Population size ({len(population)}) does not match fitnesses size ({len(fitnesses)})")
            
        selected = []
        for _ in range(len(population)):
            tournament_indices = np.random.choice(len(population), self.tournament_size, replace=False)
            tournament_fitnesses = [fitnesses[i] for i in tournament_indices]
            winner_idx = tournament_indices[np.argmin(tournament_fitnesses)]
            selected.append(population[winner_idx].copy())
        return selected

    def uniform_crossover(self, parent1, parent2):
        """Perform uniform crossover (swap bits with probability crossover_prob)."""
        child1, child2 = parent1.copy(), parent2.copy()
        for i in range(len(parent1)):
            if np.random.random() < self.crossover_prob:
                child1[i], child2[i] = child2[i], child1[i]
        return child1, child2

    def bit_flip_mutation(self, individual):
        """Perform bit-flip mutation on an individual."""
        mutated = individual.copy()
        for i in range(len(individual)):
            if np.random.random() < self.mutation_prob:
                mutated[i] = 1 - mutated[i]
        return mutated

    def local_search(self, individual):
        """
        Perform local search (slide 17): randomly explore k neighbors and
        return the best found neighbor.
        """
        current_optimum = individual.copy()
        current_fitness = self.problem.evaluate(current_optimum)
        improvement_found = True
        while improvement_found:
            improvement_found = False
            neighbors = []
            # Generate ls_k random neighbors (flip one random bit each)
            for _ in range(self.ls_k):
                neighbor = current_optimum.copy()
                flip_idx = np.random.randint(0, len(neighbor))
                neighbor[flip_idx] = 1 - neighbor[flip_idx]
                neighbors.append(neighbor)
            best_neighbor = None
            best_neighbor_fitness = float('inf')
            for neighbor in neighbors:
                fitness = self.problem.evaluate(neighbor)
                if fitness < best_neighbor_fitness:
                    best_neighbor = neighbor
                    best_neighbor_fitness = fitness
            if best_neighbor_fitness < current_fitness:
                current_optimum = best_neighbor
                current_fitness = best_neighbor_fitness
                improvement_found = True
        return current_optimum

    def calculate_population_diversity(self, population):
        """Compute average pairwise Hamming distance as a measure of diversity."""
        total_distance = 0
        count = 0
        for i in range(len(population)):
            for j in range(i + 1, len(population)):
                distance = np.sum(population[i] != population[j])
                total_distance += distance
                count += 1
        return total_distance / count if count > 0 else 0

    def should_inject_population(self):
        """Determine if population injection should occur (diversity below threshold)."""
        if len(self.diversity_history) < self.pi_width:
            return False
        recent_diversity = self.diversity_history[-self.pi_width:]
        return all(d <= self.pi_threshold for d in recent_diversity)

    def inject_population(self, population, fitnesses):
        """
        Inject a number of random individuals into the population and return updated population and fitnesses.
        
        Parameters:
        - population: Current population list
        - fitnesses: Current fitness values list
        
        Returns:
        - Tuple of (updated population, updated fitnesses)
        """
        injection = []
        injection_fitnesses = []
        for _ in range(self.pi_size):
            individual = np.random.randint(0, 2, size=self.problem.num_nodes)
            injection.append(individual)
            # Calculate fitness for the new individual
            fitness = self.problem.evaluate(individual)
            injection_fitnesses.append(fitness)
        return population + injection, fitnesses + injection_fitnesses
    
    def optimize(self, max_evaluations=100000, dynamic_update_func=None):
        """
        Main optimization loop implementing the (LS + PI) EA.
        
        Parameters:
        - max_evaluations: Maximum number of fitness evaluations.
        - dynamic_update_func: (Optional) Function that takes the current evaluation count
        and returns an updated graph (for highly-dynamic networks).
        
        Returns:
        - best_solution, best_fitness, evaluation_history, diversity_history
        """
        population = self.initialize_population()
        evaluations = 0
        fitnesses = []
        
        # Initial evaluation of the population
        for individual in population:
            fitness = self.problem.evaluate(individual)
            fitnesses.append(fitness)
            evaluations += 1
            if fitness < self.best_fitness:
                self.best_fitness = fitness
                self.best_solution = individual.copy()
        evaluation_history = [(evaluations, self.best_fitness)]
        
        generation = 0
        with tqdm(total=max_evaluations, desc="Optimizing") as pbar:
            while evaluations < max_evaluations:
                generation += 1

                # For highly-dynamic networks, update the problem's graph periodically
                if dynamic_update_func is not None:
                    new_graph = dynamic_update_func(evaluations)
                    self.problem.graph = new_graph
                    # Optionally, re-evaluate the whole population on the new graph:
                    fitnesses = [self.problem.evaluate(ind) for ind in population]
                    evaluations += len(population)
                    pbar.update(len(population))
                    # Update global best based on re-evaluation
                    for ind_fit, ind in zip(fitnesses, population):
                        if ind_fit < self.best_fitness:
                            self.best_fitness = ind_fit
                            self.best_solution = ind.copy()
                            evaluation_history.append((evaluations, self.best_fitness))
                
                # Apply local search if enabled
                if self.use_local_search:
                    best_idx = np.argmin(fitnesses)
                    current_best = population[best_idx]
                    improved_best = self.local_search(current_best)
                    improved_fitness = self.problem.evaluate(improved_best)
                    evaluations += 1
                    pbar.update(1)
                    if improved_fitness < fitnesses[best_idx]:
                        population[best_idx] = improved_best
                        fitnesses[best_idx] = improved_fitness
                        if improved_fitness < self.best_fitness:
                            self.best_fitness = improved_fitness
                            self.best_solution = improved_best.copy()
                            evaluation_history.append((evaluations, self.best_fitness))
                
                # Parent selection
                parents = self.tournament_selection(population, fitnesses)
                offspring = []
                # Crossover and mutation
                for i in range(0, len(parents), 2):
                    if i + 1 < len(parents):
                        child1, child2 = self.uniform_crossover(parents[i], parents[i+1])
                        offspring.append(self.bit_flip_mutation(child1))
                        offspring.append(self.bit_flip_mutation(child2))
                
                offspring_fitnesses = []
                for individual in offspring:
                    fitness = self.problem.evaluate(individual)
                    offspring_fitnesses.append(fitness)
                    evaluations += 1
                    pbar.update(1)
                    if fitness < self.best_fitness:
                        self.best_fitness = fitness
                        self.best_solution = individual.copy()
                        evaluation_history.append((evaluations, self.best_fitness))
                    if evaluations >= max_evaluations:
                        break
                
                # Survivor selection: (μ + λ) scheme (select best individuals)
                combined_population = population + offspring
                combined_fitnesses = fitnesses + offspring_fitnesses
                indices = np.argsort(combined_fitnesses)[:self.population_size]
                population = [combined_population[i] for i in indices]
                fitnesses = [combined_fitnesses[i] for i in indices]
                
                # Update diversity and check for injection
                diversity = self.calculate_population_diversity(population)
                self.diversity_history.append(diversity)
                if self.use_population_injection and self.should_inject_population():
                    # MODIFIED: Update both population and fitnesses together
                    population, fitnesses = self.inject_population(population, fitnesses)
                    # Count the evaluations
                    evaluations += self.pi_size
                    pbar.update(self.pi_size)
                    
                    # Check if any injected individuals are better than current best
                    for i in range(len(population) - self.pi_size, len(population)):
                        if fitnesses[i] < self.best_fitness:
                            self.best_fitness = fitnesses[i]
                            self.best_solution = population[i].copy()
                            evaluation_history.append((evaluations, self.best_fitness))
                        if evaluations >= max_evaluations:
                            break
        return self.best_solution, self.best_fitness, evaluation_history, self.diversity_history

# =============================================================================
# Graph and Simulation Functions
# =============================================================================
def create_test_graph(type="small_world", n=100, k=5, p=0.1):
    """
    Create various test graphs:
      - small_world: Watts–Strogatz small-world network.
      - scale_free: Barabási–Albert scale-free network.
      - random: Erdős–Rényi random graph.
      - NREN: Approximate reproduction of an NREN instance.
      - p2p-Gnutella31: Approximate reproduction of a p2p-Gnutella31 instance.
    """
    if type == "small_world":
        G = nx.watts_strogatz_graph(n, k, p)
    elif type == "scale_free":
        G = nx.barabasi_albert_graph(n, k)
    elif type == "random":
        G = nx.gnp_random_graph(n, p)
    elif type == "NREN":
        G = nx.watts_strogatz_graph(157, 10, 0.1)
    elif type == "p2p-Gnutella31":
        G = nx.scale_free_graph(1000).to_undirected()
    else:
        raise ValueError(f"Unknown graph type: {type}")
    G = nx.convert_node_labels_to_integers(G)
    return G

def create_dynamic_network_simulation(base_graph, model_amount=10, volatility=0.1, max_evaluations=100000):
    """
    Create a simulation of a dynamic network where the topology changes only
    occasionally. Returns a list of tuples: (evaluation_index, graph).
    
    - model_amount: Number of different models.
    - volatility: Fraction of nodes to deactivate in each model.
    """
    change_frequency = max_evaluations // model_amount
    dynamic_network = []
    for i in range(model_amount):
        eval_index = i * change_frequency
        model = base_graph.copy()
        num_nodes_to_deactivate = int(volatility * len(base_graph.nodes()))
        nodes_to_deactivate = random.sample(list(base_graph.nodes()), num_nodes_to_deactivate)
        model.remove_nodes_from(nodes_to_deactivate)
        dynamic_network.append((eval_index, model))
    return dynamic_network

def create_highly_dynamic_network_simulation(base_graph, volatility=0.1, max_evaluations=100000):
    """
    Create a simulation function for a highly dynamic network: a new network
    instance is generated for each evaluation.
    
    Returns:
    - A function that takes the current evaluation index and returns an updated graph.
    """
    def get_graph_at_evaluation(eval_index):
        model = base_graph.copy()
        num_nodes_to_deactivate = int(volatility * len(base_graph.nodes()))
        nodes_to_deactivate = random.sample(list(base_graph.nodes()), num_nodes_to_deactivate)
        model.remove_nodes_from(nodes_to_deactivate)
        return model
    return get_graph_at_evaluation

# =============================================================================
# Plotting and Comparison Functions
# =============================================================================
def plot_optimization_progress(evaluation_history, title="Optimization Progress"):
    """Plot fitness value over number of evaluations."""
    evaluations, fitnesses = zip(*evaluation_history)
    plt.figure(figsize=(10, 6))
    plt.plot(evaluations, fitnesses)
    plt.xlabel("Number of Evaluations")
    plt.ylabel("Fitness Value (lower is better)")
    plt.title(title)
    plt.grid(True)
    plt.show()

def plot_network_with_monitors(graph, solution, title="Network with Monitors"):
    """Visualize the network and highlight nodes with monitors."""
    plt.figure(figsize=(12, 10))
    node_colors = []
    for node in graph.nodes():
        # If solution is defined for the node, color red (monitor); else blue.
        if node < len(solution) and solution[node] == 1:
            node_colors.append('red')
        else:
            node_colors.append('blue')
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(graph, pos, node_color=node_colors, with_labels=True, node_size=300, font_size=10)
    plt.title(title)
    plt.tight_layout()
    plt.show()

def compare_algorithms(problem, max_evaluations=100000, repetitions=10):
    """
    Compare three strategies: Common EA, LS EA, and (LS + PI) EA.
    Returns a dictionary with final fitness and evaluation history for each algorithm.
    """
    results = {
        "Common EA": [],
        "LS EA": [],
        "(LS + PI) EA": []
    }
    for rep in range(repetitions):
        print(f"Repetition {rep+1}/{repetitions}")
        # Common EA
        common_ea = EvolutionaryOptimizer(problem, use_local_search=False, use_population_injection=False)
        _, best_fitness, eval_history, _ = common_ea.optimize(max_evaluations)
        results["Common EA"].append((best_fitness, eval_history))
        # LS EA
        ls_ea = EvolutionaryOptimizer(problem, use_local_search=True, use_population_injection=False)
        _, best_fitness, eval_history, _ = ls_ea.optimize(max_evaluations)
        results["LS EA"].append((best_fitness, eval_history))
        # (LS + PI) EA
        ls_pi_ea = EvolutionaryOptimizer(problem, use_local_search=True, use_population_injection=True)
        _, best_fitness, eval_history, _ = ls_pi_ea.optimize(max_evaluations)
        results["(LS + PI) EA"].append((best_fitness, eval_history))
    return results

def plot_comparison_results(results, max_evaluations=100000):
    """
    Plot the average fitness over evaluations for each algorithm and print final statistics.
    """
    avg_results = {}
    for algo, algo_results in results.items():
        all_histories = [history for _, history in algo_results]
        evaluations = list(range(0, max_evaluations + 1, 1000))
        interpolated_fitnesses = []
        for history in all_histories:
            eval_points, fitness_points = zip(*history)
            interp_fitness = []
            for eval_point in evaluations:
                idx = 0
                while idx < len(eval_points) - 1 and eval_points[idx + 1] <= eval_point:
                    idx += 1
                interp_fitness.append(fitness_points[idx] if idx < len(fitness_points) else fitness_points[-1])
            interpolated_fitnesses.append(interp_fitness)
        avg_fitness = np.mean(interpolated_fitnesses, axis=0)
        avg_results[algo] = (evaluations, avg_fitness)
    
    plt.figure(figsize=(12, 8))
    for algo, (evals, fitness) in avg_results.items():
        plt.plot(evals, fitness, label=algo)
    plt.xlabel("Number of Evaluations")
    plt.ylabel("Fitness Value (lower is better)")
    plt.title("Comparison of Optimization Algorithms")
    plt.legend()
    plt.grid(True)
    plt.show()
    
    print("\nFinal Results Statistics:")
    print("========================")
    for algo, algo_results in results.items():
        final_fitnesses = [fitness for fitness, _ in algo_results]
        print(f"{algo}:")
        print(f"  - Average final fitness: {np.mean(final_fitnesses):.2f}")
        print(f"  - Best final fitness: {np.min(final_fitnesses):.2f}")
        print(f"  - Worst final fitness: {np.max(final_fitnesses):.2f}")
        print(f"  - Standard deviation: {np.std(final_fitnesses):.2f}")
        print()

# =============================================================================
# OneMax Workshop Example
# =============================================================================
def onemax_workshop():
    """
    Solve the OneMax problem: maximize the number of 1s in a binary vector.
    Demonstrates a simple evolutionary algorithm.
    """
    print("OneMax Problem Workshop")
    print("======================")
    
    n = 100  # Length of binary vector
    population_size = 50
    tournament_size = 3
    crossover_prob = 0.7
    mutation_prob = 0.01
    max_generations = 100
    
    population = [np.random.randint(0, 2, size=n) for _ in range(population_size)]
    
    def onemax_fitness(individual):
        return np.sum(individual)
    
    generation = 0
    best_fitness = 0
    best_individual = None
    fitness_history = []
    
    while generation < max_generations and best_fitness < n:
        fitnesses = [onemax_fitness(ind) for ind in population]
        current_best_idx = np.argmax(fitnesses)
        current_best_fitness = fitnesses[current_best_idx]
        if current_best_fitness > best_fitness:
            best_fitness = current_best_fitness
            best_individual = population[current_best_idx].copy()
        fitness_history.append(best_fitness)
        
        # Tournament selection
        selected = []
        for _ in range(population_size):
            indices = np.random.choice(population_size, tournament_size, replace=False)
            tournament_fit = [fitnesses[i] for i in indices]
            winner = population[indices[np.argmax(tournament_fit)]].copy()
            selected.append(winner)
        
        offspring = []
        for i in range(0, population_size, 2):
            if i+1 < population_size:
                parent1, parent2 = selected[i], selected[i+1]
                if np.random.random() < crossover_prob:
                    cp = np.random.randint(1, n)
                    child1 = np.concatenate([parent1[:cp], parent2[cp:]])
                    child2 = np.concatenate([parent2[:cp], parent1[cp:]])
                else:
                    child1, child2 = parent1.copy(), parent2.copy()
                offspring.extend([child1, child2])
        # Mutation: bit flip
        for ind in offspring:
            for j in range(n):
                if np.random.random() < mutation_prob:
                    ind[j] = 1 - ind[j]
        population = offspring
        generation += 1
        print(f"Generation {generation}: Best fitness = {best_fitness}/{n}")
    
    print("\nOptimization complete!")
    print(f"Best fitness: {best_fitness}/{n}")
    print(f"Best individual: {best_individual}")
    
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, len(fitness_history) + 1), fitness_history)
    plt.xlabel("Generation")
    plt.ylabel("Best Fitness")
    plt.title("OneMax Problem Optimization")
    plt.grid(True)
    plt.show()

# =============================================================================
# Dynamic and Highly-Dynamic Network Optimization Wrappers
# =============================================================================
def run_dynamic_network_optimization():
    """
    Run optimization on a dynamic network simulation (network changes every model).
    For each model, the optimizer is run for a segment of evaluations.
    """
    print("Dynamic Network Optimization")
    base_graph = create_test_graph(type="NREN")
    model_amount = 10
    volatility = 0.1
    total_evaluations = 20000
    segment_evals = total_evaluations // model_amount
    dynamic_network = create_dynamic_network_simulation(base_graph, model_amount, volatility, total_evaluations)
    
    overall_history = []
    for idx, (eval_index, model) in enumerate(dynamic_network):
        print(f"\nOptimizing model {idx+1}/{model_amount}")
        problem = MonitorSelectionProblem(model)
        optimizer = EvolutionaryOptimizer(problem, use_local_search=True, use_population_injection=True)
        best_solution, best_fitness, eval_history, _ = optimizer.optimize(max_evaluations=segment_evals)
        overall_history.extend([(eval_index + e, f) for e, f in eval_history])
        stats = problem.get_coverage_stats(best_solution)
        print(f"Model {idx+1} - Best fitness: {best_fitness}")
        print(f"  Monitors: {stats['active_monitors']}/{stats['total_nodes']} "
              f"({stats['used_monitors_ratio']*100:.2f}%), "
              f"Edges covered: {stats['covered_edges']}/{stats['total_edges']} "
              f"({stats['covered_edges_ratio']*100:.2f}%)")
        plot_optimization_progress(eval_history, title=f"Dynamic Model {idx+1} Progress")
    # Plot overall history
    plot_optimization_progress(overall_history, title="Overall Dynamic Network Optimization Progress")

def run_highly_dynamic_network_optimization():
    """
    Run optimization on a highly-dynamic network where a new network model is generated
    for each evaluation. The dynamic_update_func is passed to the optimizer.
    """
    print("Highly-Dynamic Network Optimization")
    base_graph = create_test_graph(type="NREN")
    volatility = 0.1
    total_evaluations = 20000
    # Get the update function which generates a new graph based on current evaluation count
    dynamic_update_func = create_highly_dynamic_network_simulation(base_graph, volatility, total_evaluations)
    problem = MonitorSelectionProblem(base_graph)
    optimizer = EvolutionaryOptimizer(problem, use_local_search=True, use_population_injection=True)
    best_solution, best_fitness, eval_history, _ = optimizer.optimize(max_evaluations=total_evaluations,
                                                                      dynamic_update_func=dynamic_update_func)
    print(f"\nHighly-Dynamic Optimization - Best fitness: {best_fitness}")
    stats = problem.get_coverage_stats(best_solution)
    print(f"Monitors: {stats['active_monitors']}/{stats['total_nodes']} "
          f"({stats['used_monitors_ratio']*100:.2f}%), "
          f"Edges covered: {stats['covered_edges']}/{stats['total_edges']} "
          f"({stats['covered_edges_ratio']*100:.2f}%)")
    plot_optimization_progress(eval_history, title="Highly-Dynamic Network Optimization Progress")
    plot_network_with_monitors(problem.graph, best_solution, title="Highly-Dynamic Network with Monitors")

# =============================================================================
# Main Menu
# =============================================================================
def main():
    """Interactive menu to select the example to run."""
    print("Monitor Selection Problem Optimization")
    print("=====================================")
    print("Select an example to run:")
    print("1. Static Network Optimization")
    print("2. Dynamic Network Optimization")
    print("3. Highly-Dynamic Network Optimization")
    print("4. OneMax Workshop")
    print("5. Compare All Algorithms")
    
    choice = input("Enter your choice (1-5): ").strip()
    
    if choice == "1":
        print("\nRunning Static Network Optimization...")
        G = create_test_graph(type="NREN")
        problem = MonitorSelectionProblem(G)
        optimizer = EvolutionaryOptimizer(problem, use_local_search=True, use_population_injection=True)
        best_solution, best_fitness, eval_history, _ = optimizer.optimize(max_evaluations=20000)
        print("\nOptimization Results:")
        print(f"Best fitness: {best_fitness}")
        stats = problem.get_coverage_stats(best_solution)
        print(f"Monitors placed: {stats['active_monitors']}/{stats['total_nodes']} "
              f"({stats['used_monitors_ratio']*100:.2f}%)")
        print(f"Edges covered: {stats['covered_edges']}/{stats['total_edges']} "
              f"({stats['covered_edges_ratio']*100:.2f}%)")
        plot_optimization_progress(eval_history, "Static Network Optimization Progress")
        plot_network_with_monitors(G, best_solution, "Static Network with Monitors")
    
    elif choice == "2":
        run_dynamic_network_optimization()
    
    elif choice == "3":
        run_highly_dynamic_network_optimization()
    
    elif choice == "4":
        onemax_workshop()
    
    elif choice == "5":
        print("\nComparing Algorithms on Static Network (NREN)...")
        G = create_test_graph(type="NREN")
        problem = MonitorSelectionProblem(G)
        results = compare_algorithms(problem, max_evaluations=10000, repetitions=5)
        plot_comparison_results(results, max_evaluations=10000)
    
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()

