import pygame
import math
import random

# ===================== CONFIG =====================
WIDTH, HEIGHT = 1200, 800
FPS = 60

G = 6.67430e-11
AU = 1.496e11
SUN_MASS = 1.989e30

TIME_STEP = 86400          # 1 day
SPEED_MULTIPLIER = 1.0     # adjustable
MIN_DIST = 1e9             # collision threshold

FONT_SIZE = 14
TRAIL_LENGTH = 800

# ===================== ORBITAL DATA =====================
# (name, mass, semi-major axis (AU), eccentricity, color)
PLANETS = [
    ("Sun", SUN_MASS, 0, 0, (255, 255, 0)),
    ("Mercury", 3.301e23, 0.387, 0.206, (169, 169, 169)),
    ("Venus", 4.867e24, 0.723, 0.007, (255, 165, 0)),
    ("Earth", 5.972e24, 1.0, 0.017, (0, 102, 255)),
    ("Mars", 6.417e23, 1.524, 0.093, (255, 80, 80)),
    ("Jupiter", 1.898e27, 5.203, 0.048, (255, 215, 0)),
    ("Saturn", 5.683e26, 9.537, 0.054, (218, 165, 32)),
    ("Uranus", 8.681e25, 19.191, 0.047, (0, 255, 255)),
    ("Neptune", 1.024e26, 30.069, 0.009, (138, 43, 226))
]

# ===================== BODY CLASS =====================
class Body:
    def __init__(self, name, mass, pos, vel, color):
        self.name = name
        self.mass = mass
        self.pos = pos
        self.vel = vel
        self.color = color
        self.trail = []

    def radius(self):
        return max(4, int((self.mass / SUN_MASS) ** (1 / 3) * 12))

# ===================== SOLAR SYSTEM =====================
class SolarSystem:
    def __init__(self):
        self.bodies = []
        self.zoom = 6e9
        self.offset = [WIDTH // 2, HEIGHT // 2]
        self.paused = False

        self.font = pygame.font.Font(None, FONT_SIZE)
        self._init_bodies()

    def _init_bodies(self):
        sun = Body("Sun", SUN_MASS, [0, 0], [0, 0], PLANETS[0][4])
        self.bodies.append(sun)

        for name, mass, a_au, e, color in PLANETS[1:]:
            a = a_au * AU
            r = a * (1 - e)
            v = math.sqrt(G * SUN_MASS * (1 + e) / r)

            pos = [r, 0]
            vel = [0, v]

            self.bodies.append(Body(name, mass, pos, vel, color))

    def update(self):
        if self.paused:
            return

        forces = {b: [0, 0] for b in self.bodies}

        for i, b1 in enumerate(self.bodies):
            for b2 in self.bodies[i + 1:]:
                dx = b2.pos[0] - b1.pos[0]
                dy = b2.pos[1] - b1.pos[1]
                dist = math.hypot(dx, dy)

                if dist < MIN_DIST:
                    self._merge(b1, b2)
                    return

                force = G * b1.mass * b2.mass / dist ** 2
                fx = force * dx / dist
                fy = force * dy / dist

                forces[b1][0] += fx
                forces[b1][1] += fy
                forces[b2][0] -= fx
                forces[b2][1] -= fy

        for b in self.bodies:
            ax = forces[b][0] / b.mass
            ay = forces[b][1] / b.mass

            b.vel[0] += ax * TIME_STEP * SPEED_MULTIPLIER
            b.vel[1] += ay * TIME_STEP * SPEED_MULTIPLIER
            b.pos[0] += b.vel[0] * TIME_STEP * SPEED_MULTIPLIER
            b.pos[1] += b.vel[1] * TIME_STEP * SPEED_MULTIPLIER

            screen_pos = self.world_to_screen(b.pos)
            b.trail.append(screen_pos)
            if len(b.trail) > TRAIL_LENGTH:
                b.trail.pop(0)

    def _merge(self, b1, b2):
        if b2.mass > b1.mass:
            b1, b2 = b2, b1

        total_mass = b1.mass + b2.mass
        b1.vel[0] = (b1.vel[0]*b1.mass + b2.vel[0]*b2.mass) / total_mass
        b1.vel[1] = (b1.vel[1]*b1.mass + b2.vel[1]*b2.mass) / total_mass
        b1.mass = total_mass
        b1.name += "+"
        self.bodies.remove(b2)

    def world_to_screen(self, pos):
        x = pos[0] / self.zoom + self.offset[0]
        y = pos[1] / self.zoom + self.offset[1]
        return int(x), int(y)

    def draw(self, screen):
        screen.fill((0, 0, 0))

        for b in self.bodies:
            if len(b.trail) > 1:
                pygame.draw.lines(screen, b.color, False, b.trail, 1)

        for b in self.bodies:
            x, y = self.world_to_screen(b.pos)
            pygame.draw.circle(screen, b.color, (x, y), b.radius())

            label = self.font.render(b.name, True, (255, 255, 255))
            screen.blit(label, (x + 6, y - 6))

# ===================== MAIN =====================
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Advanced N-Body Solar System")
    clock = pygame.time.Clock()

    sim = SolarSystem()
    global SPEED_MULTIPLIER

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    sim.paused = not sim.paused
                elif event.key == pygame.K_EQUALS:
                    SPEED_MULTIPLIER *= 1.5
                elif event.key == pygame.K_MINUS:
                    SPEED_MULTIPLIER /= 1.5

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:
                    sim.zoom *= 0.9
                elif event.button == 5:
                    sim.zoom *= 1.1

        keys = pygame.key.get_pressed()
        pan_speed = 10
        if keys[pygame.K_LEFT]:
            sim.offset[0] += pan_speed
        if keys[pygame.K_RIGHT]:
            sim.offset[0] -= pan_speed
        if keys[pygame.K_UP]:
            sim.offset[1] += pan_speed
        if keys[pygame.K_DOWN]:
            sim.offset[1] -= pan_speed

        sim.update()
        sim.draw(screen)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
