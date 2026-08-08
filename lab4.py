import numpy as np
import random 
from functools import lru_cache
from tqdm import tqdm 

@lru_cache(None)

def calculate_distances(cities: list[tuple[float, float]]):
    n = len(cities)
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                dist_matrix[i][j] = np.linalg.norm(np.array(cities[i]) - np.array(cities[j]))
    return dist_matrix

# def calculate_distances_fast(cities):
#     coords = np.array(cities)
#     diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]
#     return np.sqrt((diff ** 2).sum(-1))


def route_length(route, distance_matrix):
    length = 0
    for i in range(len(route) - 1):
        length += distance_matrix[route[i]][route[i + 1]]
    
    # Добавляем возврат к начальной точке, если маршрут не замкнут
    if route[0] != route[-1]:
        length += distance_matrix[route[-1]][route[0]]

    return length


def crossover_routes(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))
    child = [-1]*size
    child[a:b] = parent1[a:b]

    ind = 0
    try:
        for city in parent2:
            if city not in child:
                while child[ind] != -1: 
                    ind += 1
                child[ind] = city
    except:
        print(child)
        print(parent1)

    child[-1] = child[0]
    return child

def mutate_route(route, mutation_rate=.2):
    if random.random() < mutation_rate:
        a, b = sorted(random.sample(range(len(route)), 2))
        route[a:b] = reversed(route[a:b])
        
    return route    



def teacher_learner_tsp(population: list[list], distance_matrix, iterations=100):
    population_size = len(population)

    fitness_cache = {}
    def fitness(route):
        key = tuple(route)
        if key not in fitness_cache:
            fitness_cache[key] = route_length(route, distance_matrix)

        return fitness_cache[key]
    
    for _ in tqdm(range(iterations), desc='PROGRESS'):
        if _ % 10 == 0:
            for i in range(population_size // 5):  # replace 20% of population
                population[i] = random.sample(range(len(distance_matrix)), len(distance_matrix))
                population[i].append(population[i][0])
        if _ % 30 == 0:
            fitness_cache.clear()

        for i in range(population_size):
            # Teaching Phase
            teacher = min(population, key=fitness)
            student = population[i]

            # teaching = generate offspring influenced by teacher
            new_student = crossover_routes(teacher, student)
            new_student = mutate_route(new_student)

            # Learning Phase
            partner = random.choice([population[j] for j in range(population_size) if i != j])
            if fitness(student) < fitness(partner):
                new_student = crossover_routes(student, partner)
            else:
                new_student = crossover_routes(partner, student)

            new_student = mutate_route(new_student)

            if fitness(new_student) < fitness(student):
                population[i] = new_student

    best_route = min(population, key=fitness)

    return best_route, fitness(best_route)

