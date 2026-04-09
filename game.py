import pygame
import random
import os

pygame.init()

# =========================
# SCREEN
# =========================
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Survivor")
  
clock = pygame.time.Clock()

# =========================
# PATH (ANTI ERROR)
# =========================
BASE_DIR = os.path.dirname(__file__)


def load_image(path, width, height):
    full_path = os.path.join(BASE_DIR, path)
    image = pygame.image.load(full_path).convert()
    image = pygame.transform.scale(image, (width, height))

    # HILANGKAN BACKGROUND HITAM
    image.set_colorkey((0, 0, 0))

    return image


# =========================
# CLASS INDUK
# =========================
class GameObject:
    def __init__(self, x, y, width, height, speed, image_path):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed
        self.image = load_image(image_path, width, height)

    def draw(self):
        screen.blit(self.image, (self.x, self.y))


# =========================
# PLAYER
# =========================
class Player(GameObject):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, speed, "assets/player.png")

    def move(self, keys_pressed):
        if keys_pressed[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys_pressed[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed


# =========================
# ENEMY
# =========================
class Enemy(GameObject):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, speed, "assets/enemy.png")

    def move(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = 0
            self.x = random.randint(0, WIDTH - self.width)


# =========================
# BULLET
# =========================
class Bullet(GameObject):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, speed, "assets/bullet.png")

    def move(self):
        self.y -= self.speed


# =========================
# COLLISION
# =========================
def is_collision(a, b):
    return (
            a.x < b.x + b.width and
            a.x + a.width > b.x and
            a.y < b.y + b.height and
            a.y + a.height > b.y
    )


# =========================
# OBJECT
# =========================
player = Player(375, 500, 60, 60, 6)
enemy = Enemy(random.randint(0, 740), 0, 60, 60, 4)
bullets = []

score = 0
lives = 3
font = pygame.font.SysFont(None, 36)

running = True

# =========================
# GAME LOOP
# =========================
while running:
    screen.fill((10, 10, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append(Bullet(player.x + 25, player.y, 15, 25, 8))

    # INPUT
    keys_pressed = pygame.key.get_pressed()
    player.move(keys_pressed)

    # MOVE ENEMY
    enemy.move()

    # BULLET
    for bullet in bullets[:]:
        bullet.move()

        if bullet.y < 0:
            bullets.remove(bullet)

        if is_collision(bullet, enemy):
            bullets.remove(bullet)
            enemy.y = 0
            enemy.x = random.randint(0, WIDTH - enemy.width)
            score += 1

    # PLAYER HIT
    if is_collision(player, enemy):
        lives -= 1
        enemy.y = 0
        enemy.x = random.randint(0, WIDTH - enemy.width)

    # GAME OVER
    if lives <= 0:
        text = font.render("GAME OVER", True, (255, 0, 0))
        screen.blit(text, (300, 250))
        pygame.display.update()
        pygame.time.delay(2000)
        running = False

    # DRAW
    player.draw()
    enemy.draw()

    for bullet in bullets:
        bullet.draw()

    # UI
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))

    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (10, 40))

    pygame.display.update()
    clock.tick(60)

pygame.quit()