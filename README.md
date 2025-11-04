# Chirikov Standard Map

A Python implementation of the Chirikov Standard Map, also known as the Kicked Rotor or Taylor-Chirikov map. This is a well-known dynamical system that exhibits a transition from regular to chaotic behavior as the stochasticity parameter K increases.

## What is the Chirikov Standard Map?

The Chirikov Standard Map is a discrete-time dynamical system defined by:
- p_{n+1} = p_n + K * sin(θ_n)
- θ_{n+1} = θ_n + p_{n+1} (mod 2π)

Where:
- θ is the angular position
- p is the momentum
- K is the stochasticity parameter that controls the level of chaos


## Requirements

- Python 3.12 or higher
- NumPy
- Matplotlib

## Installation

1. Clone this repository:
```bash
git clone https://github.com/roholazandie/chirikov-standard-map.git
cd chirikov-standard-map
```

2. Install dependencies using uv (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install -r requirements.txt
```

## Usage

Run the main script to generate visualizations for different K values:

```bash
python main.py
```

This will create several PNG files showing the phase space for different stochasticity parameters:
- K = 0.5 (low chaos, mostly regular motion)
- K = 0.9 (moderate chaos, mixed regular/chaotic regions)
- K = 1.5 (high chaos, widespread chaotic behavior)
- K = 3.0 (extreme chaos, global chaotic motion)

## Understanding the Results

The visualizations show the Poincaré surface of section, where each point represents the state of the system at discrete time intervals. Different colors represent different initial conditions (orbits).

- **Regular motion**: Forms closed curves or islands
- **Chaotic motion**: Appears as scattered points filling regions
- **Mixed behavior**: Shows both regular islands and chaotic seas

The transition to chaos occurs around K ≈ 0.97, known as the critical value where the last Kolmogorov-Arnold-Moser (KAM) torus is destroyed.

## Customization

You can modify the visualization by adjusting parameters in the `plot_chirikov_map()` function:
- `K`: Stochasticity parameter
- `num_orbits`: Number of different initial conditions
- `iterations`: Number of iterations per orbit
- `initial_mode`: 'random' or 'grid' for initial condition distribution

## Physical Interpretation

This map models the dynamics of a periodically kicked rotor, which appears in various physical systems including:
- Atoms in optical lattices
- Charged particles in electromagnetic fields
- Josephson junctions
- Celestial mechanics problems