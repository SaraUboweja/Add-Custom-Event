import pygame
import random
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
FONT_SIZE = 72
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Circle Collision Game")
font = pygame.font.SysFont("Times New Roman", FONT_SIZE)
clock = pygame.time.Clock()
class Circle(pygame.sprite.Sprite):
    def __init__(self, color, radius):
        super().__init__()
        self.radius = radius
        self.image = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, color, (radius, radius), radius)
        self.rect = self.image.get_rect()
    def move(self, dx, dy):
        self.rect.x = max(0, min(self.rect.x + dx, SCREEN_WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y + dy, SCREEN_HEIGHT - self.rect.height))
player = Circle(pygame.Color("black"), 15)
player.rect.x = random.randint(0, SCREEN_WIDTH - player.rect.width)
player.rect.y = random.randint(0, SCREEN_HEIGHT - player.rect.height)
target = Circle(pygame.Color("red"), 15)
target.rect.x = random.randint(0, SCREEN_WIDTH - target.rect.width)
target.rect.y = random.randint(0, SCREEN_HEIGHT - target.rect.height)
all_sprites = pygame.sprite.Group(player, target)
running = True
won = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if not won:
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        dy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
        player.move(dx, dy)
        if player.rect.colliderect(target.rect):
            won = True
            all_sprites.remove(target)
    screen.fill(pygame.Color("white"))
    all_sprites.draw(screen)
    if won:
        win_text = font.render("You Win!", True, pygame.Color("black"))
        screen.blit(
            win_text,
            ((SCREEN_WIDTH - win_text.get_width()) // 2,
             (SCREEN_HEIGHT - win_text.get_height()) // 2)
        )
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
