import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba


def mod2pi(x):
    """Modulo 2π operation ensuring result is in [0, 2π)"""
    x = x % (2 * np.pi)
    if x < 0:
        x += 2 * np.pi
    return x


def chirikov_map(theta, p, K):
    """
    Chirikov standard map iteration

    Parameters:
    -----------
    theta : float
        Angular position
    p : float
        Momentum
    K : float
        Stochasticity parameter

    Returns:
    --------
    tuple : (new_theta, new_p)
    """
    new_p = p + K * np.sin(theta)
    new_theta = mod2pi(theta + new_p)
    return new_theta, new_p


def compute_orbit(theta0, p0, K, iterations):
    """
    Compute orbit trajectory for given initial conditions

    Parameters:
    -----------
    theta0 : float
        Initial angular position
    p0 : float
        Initial momentum
    K : float
        Stochasticity parameter
    iterations : int
        Number of iterations

    Returns:
    --------
    tuple : (theta_array, p_array)
    """
    theta_vals = np.zeros(iterations)
    p_vals = np.zeros(iterations)

    theta = theta0
    p = p0

    for i in range(iterations):
        theta, p = chirikov_map(theta, p, K)
        theta_vals[i] = theta
        p_vals[i] = p

    return theta_vals, p_vals


def plot_chirikov_map(K=0.9, num_orbits=10, iterations=2000,
                      initial_mode='random', figsize=(12, 10)):
    """
    Plot Chirikov standard map (Poincaré surface of section)

    Parameters:
    -----------
    K : float
        Stochasticity parameter (default: 0.9)
    num_orbits : int
        Number of different initial conditions (default: 10)
    iterations : int
        Number of iterations per orbit (default: 2000)
    initial_mode : str
        'random' or 'grid' - method for generating initial conditions
    figsize : tuple
        Figure size (default: (12, 10))
    """
    # Color palette for different orbits
    colors = [
        '#FF006E', '#FB5607', '#FFBE0B', '#8338EC', '#3A86FF',
        '#06FFB4', '#FF4365', '#00F5FF', '#FFF700', '#C77DFF'
    ]

    # Create figure
    fig, ax = plt.subplots(figsize=figsize, facecolor='black')
    ax.set_facecolor('black')

    # Generate initial conditions
    if initial_mode == 'grid':
        grid_size = int(np.ceil(np.sqrt(num_orbits)))
        initial_conditions = []
        for i in range(grid_size):
            for j in range(grid_size):
                theta0 = (i / grid_size) * 2 * np.pi
                p0 = ((j / grid_size) - 0.5) * 2 * np.pi
                initial_conditions.append((theta0, p0))
    else:  # random
        initial_conditions = [
            (np.random.uniform(0, 2 * np.pi),
             np.random.uniform(-np.pi, np.pi))
            for _ in range(num_orbits)
        ]

    # Plot each orbit
    for idx, (theta0, p0) in enumerate(initial_conditions):
        color = colors[idx % len(colors)]

        # Compute orbit
        theta_vals, p_vals = compute_orbit(theta0, p0, K, iterations)

        # Plot with transparency
        ax.scatter(theta_vals, p_vals, c=color, s=0.5, alpha=0.3,
                   edgecolors='none', rasterized=True)

    # Styling
    ax.set_xlim(0, 2 * np.pi)
    ax.set_ylim(-np.pi, np.pi)
    ax.set_xlabel('θ (radians)', fontsize=14, color='white')
    ax.set_ylabel('p (momentum)', fontsize=14, color='white')
    ax.set_title(f"Chirikov Standard Map - Poincaré Surface of Section\nK = {K}",
                 fontsize=16, color='white', pad=20)

    # Grid styling
    ax.grid(True, color='#333333', linestyle='-', linewidth=0.5, alpha=0.3)
    ax.axhline(y=0, color='#555555', linewidth=1, alpha=0.5)
    ax.axvline(x=np.pi, color='#555555', linewidth=1, alpha=0.5)

    # Tick styling
    ax.tick_params(colors='white', labelsize=11)

    # Set x-axis ticks to show π multiples
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels(['0', 'π/2', 'π', '3π/2', '2π'])
    ax.set_yticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_yticklabels(['-π', '-π/2', '0', 'π/2', 'π'])

    # Add chaos level annotation
    if K < 0.5:
        chaos_text = 'Low Chaos'
        chaos_color = '#06FFB4'
    elif K < 1:
        chaos_text = 'Moderate Chaos'
        chaos_color = '#FFBE0B'
    elif K < 4:
        chaos_text = 'High Chaos'
        chaos_color = '#FB5607'
    else:
        chaos_text = 'Extreme Chaos'
        chaos_color = '#FF006E'

    ax.text(0.02, 0.98, f'Chaos Level: {chaos_text}',
            transform=ax.transAxes, fontsize=12, color=chaos_color,
            verticalalignment='top', weight='bold',
            bbox=dict(boxstyle='round', facecolor='black', alpha=0.7,
                      edgecolor=chaos_color, linewidth=2))

    # Add equations (fixed \pmod issue)
    equations_text = r'$p_{n+1} = p_n + K \cdot \sin(\theta_n)$' + '\n' + \
                     r'$\theta_{n+1} = \theta_n + p_{n+1} \, (\mathrm{mod} \, 2\pi)$'
    ax.text(0.98, 0.02, equations_text, transform=ax.transAxes,
            fontsize=11, color='white', verticalalignment='bottom',
            horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='black', alpha=0.7,
                      edgecolor='white', linewidth=1))

    plt.tight_layout()
    return fig, ax


# Example usage
if __name__ == "__main__":
    # Create plots for different K values
    K_values = [0.5, 0.9, 1.5, 3.0]

    for K in K_values:
        fig, ax = plot_chirikov_map(K=K, num_orbits=15, iterations=3000,
                                    initial_mode='random')
        plt.savefig(f'chirikov_map_K_{K}.png', dpi=150, facecolor='black')
        plt.show()

    # Create a grid initial conditions example
    fig, ax = plot_chirikov_map(K=0.9, num_orbits=16, iterations=2000,
                                initial_mode='grid')
    plt.savefig('chirikov_map_grid.png', dpi=150, facecolor='black')
    plt.show()