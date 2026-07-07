import time
import random
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

class GeneticOptimizer:
    def __init__(self, emergency_id, base_assignment, available_resources, callback=None):
        self.emergency_id = emergency_id
        self.base_assignment = base_assignment
        self.resources = available_resources
        self.callback = callback
        
        # GA Parameters
        self.pop_size = 50
        self.generations = 100
        self.mutation_rate = 0.1
        self.crossover_rate = 0.8
        self.elite_size = 2
        
    def generate_initial_population(self):
        population = [self.base_assignment]
        
        # Generate random mutations of the base assignment to form the rest of the population
        for _ in range(self.pop_size - 1):
            mutated = dict(self.base_assignment)
            # Swap a random attribute with an available resource
            attribute_to_swap = random.choice(['vehicle', 'driver', 'route'])
            if self.resources.get(attribute_to_swap):
                mutated[attribute_to_swap] = random.choice(self.resources[attribute_to_swap])
            population.append(mutated)
            
        return population
        
    def calculate_fitness(self, individual):
        """
        Calculates fitness score for a given dispatch plan.
        Higher is better.
        """
        score = 100.0
        
        # Vehicle fuel penalty
        vehicle = individual.get('vehicle')
        if vehicle:
            fuel = float(vehicle.get('fuel_level', 100))
            if fuel < 30:
                score -= (30 - fuel) * 0.5
                
        # Driver fatigue penalty
        driver = individual.get('driver')
        if driver:
            hours = float(driver.get('current_hours', 0))
            max_hours = float(driver.get('max_working_hours', 8))
            if hours > max_hours * 0.8:
                score -= (hours - (max_hours * 0.8)) * 2
                
        # Route distance/time penalty
        route = individual.get('route')
        if route:
            distance = float(route.get('distance_km', 10))
            time_est = float(route.get('estimated_time_min', 15))
            score -= (distance * 0.5) + (time_est * 0.3)
            if route.get('traffic_level') == 'heavy':
                score -= 10
            elif route.get('traffic_level') == 'gridlock':
                score -= 25
                
        # Hospital load penalty
        hospital = individual.get('hospital')
        if hospital:
            patients = float(hospital.get('current_patients', 0))
            beds = float(hospital.get('total_beds', 100))
            occupancy = (patients / beds) * 100 if beds > 0 else 100
            if occupancy > 80:
                score -= (occupancy - 80) * 0.5
                
        return max(0.1, round(score, 2))
        
    def tournament_selection(self, population, fitnesses, k=3):
        selected = []
        for _ in range(2): # Select 2 parents
            competitors = random.sample(list(zip(population, fitnesses)), k)
            winner = max(competitors, key=lambda x: x[1])[0]
            selected.append(winner)
        return selected[0], selected[1]
        
    def two_point_crossover(self, parent1, parent2):
        if random.random() > self.crossover_rate:
            return dict(parent1), dict(parent2)
            
        keys = list(parent1.keys())
        if len(keys) < 3:
            return dict(parent1), dict(parent2)
            
        pt1, pt2 = sorted(random.sample(range(len(keys)), 2))
        
        child1, child2 = dict(parent1), dict(parent2)
        
        for i in range(pt1, pt2):
            key = keys[i]
            child1[key], child2[key] = child2[key], child1[key]
            
        return child1, child2
        
    def swap_mutation(self, individual):
        if random.random() < self.mutation_rate:
            keys = [k for k in ['vehicle', 'driver', 'route'] if self.resources.get(k)]
            if keys:
                key = random.choice(keys)
                individual[key] = random.choice(self.resources[key])
        return individual

    def optimize(self):
        population = self.generate_initial_population()
        best_overall = None
        best_fitness = -1
        
        for generation in range(self.generations):
            fitnesses = [self.calculate_fitness(ind) for ind in population]
            
            # Find best in generation
            gen_best_idx = fitnesses.index(max(fitnesses))
            gen_best = population[gen_best_idx]
            gen_best_fit = fitnesses[gen_best_idx]
            
            if gen_best_fit > best_fitness:
                best_overall = gen_best
                best_fitness = gen_best_fit
                
            # Broadcast update
            if self.callback and generation % 5 == 0:
                self.callback('generation_update', {
                    'generation': generation,
                    'best_fitness': best_fitness,
                    'avg_fitness': round(sum(fitnesses)/len(fitnesses), 2),
                    'diversity': len(set([str(sorted(d.items())) for d in population])), # Mock diversity count
                    'mutation_count': int(self.mutation_rate * self.pop_size * generation)
                })
                time.sleep(0.05) # Visual delay for UI
                
            # Next generation
            new_population = []
            
            # Elite Preservation
            elite_indices = sorted(range(len(fitnesses)), key=lambda i: fitnesses[i], reverse=True)[:self.elite_size]
            for idx in elite_indices:
                new_population.append(dict(population[idx]))
                
            # Evolution
            while len(new_population) < self.pop_size:
                p1, p2 = self.tournament_selection(population, fitnesses)
                c1, c2 = self.two_point_crossover(p1, p2)
                c1 = self.swap_mutation(c1)
                c2 = self.swap_mutation(c2)
                new_population.extend([c1, c2])
                
            population = new_population[:self.pop_size]
            
        if self.callback:
            self.callback('complete', {
                'best_solution': self._format_solution(best_overall),
                'fitness_score': best_fitness
            })
            
        return best_overall, best_fitness

    def _format_solution(self, assignment):
        formatted = {}
        for k, v in assignment.items():
            if k == 'vehicle': formatted[k] = v.get('vehicle_code', 'Unknown')
            elif k == 'driver': formatted[k] = v.get('full_name', 'Unknown')
            elif k == 'hospital': formatted[k] = v.get('name', 'Unknown')
            elif k == 'route': formatted[k] = f"Route {v.get('id', '')}"
            else: formatted[k] = str(v)
        return formatted
