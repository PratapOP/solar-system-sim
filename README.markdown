# N-Body Solar System Simulation

A realistic 2D N-body simulation of the solar system, where planets orbit the Sun under gravitational forces. Built with Pygame for real-time visualization, including orbital trails and time progression display.

## Description

This project simulates the motion of the Sun and major planets (Mercury through Neptune) using Newton's law of universal gravitation in an N-body approximation. The simulation accounts for mutual gravitational interactions (though the Sun dominates). Planets follow elliptical orbits with realistic initial conditions. The visualization includes starry background, orbital trails, and a time counter showing elapsed simulation years/days.

Watch as planets trace their paths around the Sun over accelerated time!

## Features

- **Realistic Physics**: N-body gravitational calculations with accurate masses, distances, and orbital parameters
- **Visual Trails**: Glowing orbital paths for each planet
- **Time Acceleration**: Simulation runs at 1 day per frame (60 days/second at 60 FPS)
- **Scalable View**: Astronomical units scaled for screen display
- **Starfield Background**: Immersive space environment
- **Configurable**: Easy to add more bodies or adjust parameters

## Requirements

- Python 3.x
- Pygame (`pip install pygame`)

## Installation

1. Clone or download this repository.
2. Install dependencies:
   ```
   pip install pygame
   ```
3. Run the simulation:
   ```
   python main.py
   ```

## Usage

Execute `main.py` to launch the simulation window. 

- **Controls**: Close the window to exit
- **View**: Planets start in aligned positions for clear orbit visualization
- **Time Display**: Top-left shows elapsed simulation time in years and days

The simulation accelerates time dramatically—watch Jupiter complete an orbit in about 2 minutes!

## Physics Explanation

### Newton's Law of Gravitation
Force between bodies i and j:

\[ F = G \frac{m_i m_j}{r^2} \]

- \( G = 6.67430 \times 10^{-11} \) m³/kg/s²
- Positions updated via Euler integration: \( \vec{v} \leftarrow \vec{v} + \vec{a} \Delta t \), \( \vec{r} \leftarrow \vec{r} + \vec{v} \Delta t \)
- \( \Delta t = 86400 \) s (1 day) per step

### Orbital Parameters
Uses real astronomical data:
- Semi-major axes in AU (1 AU = 1.496 × 10¹¹ m)
- Eccentricities approximated for near-circular orbits
- Initial velocities set for stable orbits around Sun

### Scaling
- **Distance**: 1 pixel ≈ 1 × 10⁹ m (1 Gm)
- **Size**: Planets scaled up dramatically for visibility (real planets would be invisible dots!)
- **Sun**: Central yellow body with glowing outline

## Configuration

Edit constants in `main.py`:
- `NUM_PLANETS`: Add dwarf planets or moons (update `ORBITAL_PARAMS`)
- `TIME_STEP`: Adjust simulation speed (smaller = slower, more accurate)
- `SCALE`: Zoom in/out (smaller value = zoomed in)
- `TRAIL_LENGTH`: Length of orbital trail history
- `FPS`: Rendering framerate

## Project Structure

- `main.py`: Core simulation and rendering
- `README.md`: This documentation
- `LICENSE`: MIT License

## Demo

![Solar System Simulation](demo.gif)  
*(Add your own GIF recording here after running!)*

## License

MIT License. See `LICENSE` for details.

## Credits

- Astronomical data from NASA planetary fact sheets
- Built with Pygame for Python game development