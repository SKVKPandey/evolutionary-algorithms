# Evolutionary algorithms

Two optimisation algorithms written from scratch in Python (August 2023).

| File | Algorithm | Problem |
|---|---|---|
| `sga.py` | Simple genetic algorithm: selection, crossover and mutation over a population | Function optimisation |
| `aco_tsp.py` | Ant colony optimisation | Travelling salesman: ants lay pheromone on short tours, and the best route emerges over iterations |

```bash
pip install numpy matplotlib
python sga.py
python aco_tsp.py
```
