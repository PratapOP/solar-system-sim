import pygame
import math
import random

# Configuration
FPS = 60
WIDTH, HEIGHT = 1200, 800
SCALE = 1e9        # meters per pixel (1 Gm/px for astronomical scales)
NUM_PLANETS = 8    # Including Sun as central body
TIME_STEP = 86400  # one day in seconds for simulation step
G_CONST = 6.67430e-11  # gravitational constant (m³/kg/s²)
SUN_MASS = 1.989e30    # kg
PLANET_COLORS = [
    (255, 255, 0),   # Sun - Yellow
    (128, 128, 128), # Mercury - Gray
    (255, 165, 0),   # Venus - Orange
    (0, 0, 255),     # Earth - Blue
    (255, 0, 0),     # Mars - Red
    (255, 215, 0),   # Jupiter - Gold
    (218, 165, 32),  # Saturn - Goldenrod
    (0, 255, 255),   # Uranus - Cyan
    (138, 43, 226)   # Neptune - Blue-violet
]
TRAIL_LENGTH = 1000
RADIUS_SCALE = 1e-9  # Scale down planet sizes for visibility

# Realistic orbital parameters (semi-major axis in AU, converted to meters)
AU = 1.496e11
ORBITAL_PARAMS = [
    # (mass_kg, semi_major_axis_AU, eccentricity, initial_angle_rad)
    (SUN_MASS, 0, 0, 0),  # Sun
    (3.301e23, 0.387, 0.206, 0),     # Mercury
    (4.867e24, 0.723, 0.007, 0),     # Venus
    (5.972e24, 1.000, 0.017, 0),     # Earth
    (6.417e23, 1.524, 0.093, 0),     # Mars
    (1.898e27, 5.203, 0.048, 0),     # Jupiter
    (5.683e26, 9.537, 0.054, 0),     # Saturn
    (8.681e25, 19.191, 0.047, 0),    # Uranus
    (1.024e26, 30.069, 0.009, 0)     # Neptune
]

class SolarSystem:
    def __init__(self):
        self.positions = []
        self.velocities = []
        self.masses = []
        self.colors = []
        self.trails = []
        
        # Initialize central Sun
        self.positions.append([0, 0])
        self.velocities.append([0, 0])
        self.masses.append(SUN_MASS)
        self.colors.append(PLANET_COLORS[0])
        self.trails.append([])
        
        # Initialize planets with circular orbits approximation
        for i in range(1, NUM_PLANETS):
            mass, a_au, ecc, init_angle = ORBITAL_PARAMS[i]
            a = a_au * AU
            
            # Position
            x = a * math.cos(init_angle)
            y = a * math.sin(init_angle)
            self.positions.append([x, y])
            
            # Velocity for circular orbit (v = sqrt(GM/r))
            v = math.sqrt(G_CONST * SUN_MASS / a)
            vx = -v * math.sin(init_angle)
            vy = v * math.cos(init_angle)
            self.velocities.append([vx, vy])
            
            self.masses.append(mass)
            self.colors.append(PLANET_COLORS[i])
            self.trails.append([])
    
    def update(self):
        forces = [[0.0, 0.0] for _ in range(NUM_PLANETS)]
        
        # N-body force calculation (simplified, Sun dominates but includes all)
        for i in range(NUM_PLANETS):
            x1, y1 = self.positions[i]
            m1 = self.masses[i]
            for j in range(i + 1, NUM_PLANETS):
                x2, y2 = self.positions[j]
                m2 = self.masses[j]
                dx = x2 - x1
                dy = y2 - y1
                dist_sq = dx**2 + dy**2
                if dist_sq < 1e10:  # Avoid singularity
                    continue
                dist = math.sqrt(dist_sq)
                force_mag = G_CONST * m1 * m2 / dist_sq
                fx = force_mag * (dx / dist)
                fy = force_mag * (dy / dist)
                forces[i][0] += fx
                forces[i][1] += fy
                forces[j][0] -= fx
                forces[j][1] -= fy
        
        # Update velocities and positions
        for idx in range(NUM_PLANETS):
            fx, fy = forces[idx]
            ax = fx / self.masses[idx]
            ay = fy / self.masses[idx]
            self.velocities[idx][0] += ax * TIME_STEP
            self.velocities[idx][1] += ay * TIME_STEP
            self.positions[idx][0] += self.velocities[idx][0] * TIME_STEP
            self.positions[idx][1] += self.velocities[idx][1] * TIME_STEP
        
        # Update trails
        for idx in range(NUM_PLANETS):
            trail_pos = (self.positions[idx][0] / SCALE + WIDTH // 2, 
                         self.positions[idx][1] / SCALE + HEIGHT // 2)
            self.trails[idx].append(trail_pos)
            if len(self.trails[idx]) > TRAIL_LENGTH:
                self.trails[idx].pop(0)
    
    def draw(self, screen):
        # Draw starfield background
        screen.fill((0, 0, 0))
        for _ in range(200):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            pygame.draw.circle(screen, (255, 255, 255), (x, y), 1)
        
        # Draw trails
        for idx in range(1, NUM_PLANETS):  # Skip Sun trail
            if len(self.trails[idx]) > 1:
                trail_points = [(int(x), int(y)) for x, y in self.trails[idx]]
                pygame.draw.lines(screen, self.colors[idx], False, trail_points, 1)
        
        # Draw bodies
        for idx in range(NUM_PLANETS):
            x = int(self.positions[idx][0] / SCALE + WIDTH // 2)
            y = int(self.positions[idx][1] / SCALE + HEIGHT // 2)
            radius = int(math.sqrt(self.masses[idx]) * RADIUS_SCALE * 1000) + 3  # Scaled for visibility
            if idx == 0:  # Sun
                pygame.draw.circle(screen, self.colors[idx], (x, y), radius)
                pygame.draw.circle(screen, (255, 255, 0), (x, y), radius, 2)
            else:
                pygame.draw.circle(screen, self.colors[idx], (x, y), radius)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("N-Body Solar System Simulation")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    
    sim = SolarSystem()
    running = True
    sim_time = 0
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        sim.update()
        sim_time += TIME_STEP
        
        screen.fill((0, 0, 0))
        sim.draw(screen)
        
        # Display time
        days = int(sim_time / 86400)
        years = days // 365
        text = font.render(f"Time: {years} years, {days % 365} days", True, (255, 255, 255))
        screen.blit(text, (10, 10))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()

if __name__ == "__main__":
    main()