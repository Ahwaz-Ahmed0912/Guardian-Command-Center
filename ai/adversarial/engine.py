import time
import math

class DecisionEngine:
    """
    Minimax with Alpha-Beta Pruning.
    Evaluates the robustness of the genetic algorithm's dispatch plan against adversarial events.
    (e.g. Sudden traffic spikes, hospital at capacity).
    """
    def __init__(self, emergency_id, optimized_assignment, callback=None):
        self.emergency_id = emergency_id
        self.assignment = optimized_assignment
        self.callback = callback
        self.max_depth = 4
        self.nodes_visited = 0
        self.nodes_pruned = 0
        
    def execute(self):
        self.nodes_visited = 0
        self.nodes_pruned = 0
        
        # Initial State: Depth 0, Alpha=-inf, Beta=inf, is_maximizing=True
        best_score = self.minimax(0, -math.inf, math.inf, True, "Initial Dispatch Plan")
        
        if self.callback:
            self.callback('complete', {
                'evaluation_score': round(best_score, 2),
                'nodes_visited': self.nodes_visited,
                'nodes_pruned': self.nodes_pruned
            })
            
        return best_score
        
    def minimax(self, depth, alpha, beta, is_maximizing, node_name):
        self.nodes_visited += 1
        
        if self.callback:
            self.callback('node_visit', {
                'depth': depth,
                'node_name': node_name,
                'is_maximizing': is_maximizing,
                'alpha': round(alpha, 2) if alpha != -math.inf else "-∞",
                'beta': round(beta, 2) if beta != math.inf else "∞"
            })
            time.sleep(0.05) # Visual delay for tree rendering
            
        if depth == self.max_depth:
            # Leaf node evaluation
            return self.evaluate_state(node_name)
            
        if is_maximizing:
            max_eval = -math.inf
            # AI Options (Reroute, Switch Hospital, Request Backup)
            branches = ["Reroute Vehicle", "Change Hospital", "Proceed Normally"]
            for branch in branches:
                ev = self.minimax(depth + 1, alpha, beta, False, branch)
                max_eval = max(max_eval, ev)
                alpha = max(alpha, ev)
                if beta <= alpha:
                    self.nodes_pruned += 1
                    break
            return max_eval
        else:
            min_eval = math.inf
            # Adversary Options (Traffic Jam, Hospital Full, Vehicle Breakdown)
            branches = ["Sudden Traffic Jam", "Hospital Reaches Capacity", "Vehicle Breakdown"]
            for branch in branches:
                ev = self.minimax(depth + 1, alpha, beta, True, branch)
                min_eval = min(min_eval, ev)
                beta = min(beta, ev)
                if beta <= alpha:
                    self.nodes_pruned += 1
                    break
            return min_eval
            
    def evaluate_state(self, state_name):
        """
        Mock evaluation function returning a robust score based on the state branch.
        """
        base_score = 80
        if state_name == "Proceed Normally":
            return base_score + 10
        elif state_name == "Reroute Vehicle":
            return base_score - 5
        elif state_name == "Change Hospital":
            return base_score - 10
        elif state_name == "Sudden Traffic Jam":
            return base_score - 20
        elif state_name == "Hospital Reaches Capacity":
            return base_score - 25
        elif state_name == "Vehicle Breakdown":
            return base_score - 40
        return base_score
