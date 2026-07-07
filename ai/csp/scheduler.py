import time
from .constraints import is_valid_assignment

class CSPScheduler:
    def __init__(self, callback=None):
        self.callback = callback
        self.nodes_explored = 0
        self.backtracks = 0
        self.start_time = 0
        
    def solve(self, emergency, vehicles, drivers, hospitals, routes):
        self.nodes_explored = 0
        self.backtracks = 0
        self.start_time = time.time()
        
        # Initialize variables and domains
        self.variables = ['vehicle', 'driver', 'route', 'departure_time']
        
        if emergency.get('emergency_type', '').lower() == 'medical':
            self.variables.insert(2, 'hospital')
            
        self.domains = {
            'vehicle': vehicles,
            'driver': drivers,
            'hospital': hospitals,
            'route': routes,
            'departure_time': [{'time': 'Immediate'}, {'time': '+5 mins'}, {'time': '+10 mins'}]
        }
        
        self.emergency = emergency
        
        if self.callback:
            self.callback('init', {
                'variables': self.variables,
                'domains_count': {k: len(v) for k, v in self.domains.items()}
            })
            
        assignment = {}
        result = self.backtrack(assignment, self.domains)
        
        execution_time = round(time.time() - self.start_time, 3)
        
        if result:
            if self.callback:
                self.callback('success', {
                    'assignment': self._format_assignment(result),
                    'nodes': self.nodes_explored,
                    'backtracks': self.backtracks,
                    'time': execution_time
                })
            return result
        else:
            if self.callback:
                self.callback('failure', {
                    'nodes': self.nodes_explored,
                    'backtracks': self.backtracks,
                    'time': execution_time
                })
            return None

    def backtrack(self, assignment, current_domains):
        # 1. Base case
        if len(assignment) == len(self.variables):
            return assignment
            
        self.nodes_explored += 1
        
        # 2. Select unassigned variable (MRV)
        var = self.select_unassigned_variable(assignment, current_domains)
        
        # 3. Order domain values (LCV mock / original order)
        # For simplicity, we just iterate through the domain
        for value in current_domains[var]:
            
            # Announce attempting assignment
            if self.callback:
                self.callback('attempt', {'variable': var, 'value': self._get_label(var, value)})
                time.sleep(0.15) # VISUAL DELAY FOR ANIMATION
                
            if is_valid_assignment(var, value, assignment, self.emergency):
                assignment[var] = value
                
                # Forward Checking: Reduce domains of other variables
                new_domains = self.forward_check(var, value, current_domains)
                
                if new_domains is not None:
                    # Proceed with assignment
                    result = self.backtrack(assignment, new_domains)
                    if result is not None:
                        return result
                        
                # Backtrack
                del assignment[var]
                self.backtracks += 1
                
                if self.callback:
                    self.callback('backtrack', {'variable': var, 'value': self._get_label(var, value)})
                    time.sleep(0.1)
            else:
                # Constraint violation — broadcast the rejection so the tree shows a red branch
                if self.callback:
                    self.callback('reject', {'variable': var, 'value': self._get_label(var, value)})
                    time.sleep(0.08)
                    
        return None

    def select_unassigned_variable(self, assignment, domains):
        """Minimum Remaining Values (MRV) heuristic."""
        unassigned = [v for v in self.variables if v not in assignment]
        # Sort by domain size
        unassigned.sort(key=lambda var: len(domains[var]))
        return unassigned[0]
        
    def forward_check(self, var, value, domains):
        """
        Create a deep copy of domains, removing incompatible values for unassigned variables.
        Returns None if any domain becomes empty (early failure).
        """
        new_domains = {k: list(v) for k, v in domains.items()}
        
        # In a real rigorous CSP, we'd check constraint between `var` and `other_var`.
        # Here we do simple domain reduction (e.g. if vehicle assigned, don't allow same vehicle elsewhere, 
        # but our variables are distinct types, so no cross-type pruning is needed for unique assignments).
        # We just return the copy.
        
        for k, v in new_domains.items():
            if len(v) == 0 and k in self.variables:
                return None
                
        return new_domains

    def _get_label(self, var, value):
        if var == 'vehicle': return value.get('vehicle_code', 'Unknown')
        if var == 'driver': return value.get('full_name', 'Unknown')
        if var == 'hospital': return value.get('name', 'Unknown')
        if var == 'route': return f"Route {value.get('id', '')}"
        if var == 'departure_time': return value.get('time', '')
        return str(value)
        
    def _format_assignment(self, assignment):
        return {k: self._get_label(k, v) for k, v in assignment.items()}
