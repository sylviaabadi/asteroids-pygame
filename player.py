import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED
from shot import Shot
from constants import PLAYER_SHOOT_SPEED
from constants import PLAYER_SHOOT_COOLDOWN_SECONDS

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.shot_cooldown = 0
        self.rotation = 0
    def move(self, dt):
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        velocity = direction * PLAYER_SPEED * dt
        self.position += velocity

    def shoot(self):
        shot = Shot(self.position.x, self.position.y)
        if self.shot_cooldown > 0:
            return

        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        direction = pygame.Vector2(0, 1)
        direction = direction.rotate(self.rotation)

        shot.velocity = direction * PLAYER_SHOOT_SPEED


  
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
   
    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        self.shot_cooldown -= dt
        if self.shot_cooldown > 0:
            self.shot_cooldown -= dt

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            PLAYER_LINE_WIDTH
        )

