import pygame
import random
import time

pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Two Sprites with Random Colors")

class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.color = self.random_color()
        self.image.fill(self.color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def random_color(self):
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    def change_color(self):
        self.color = self.random_color()
        self.image.fill(self.color)

sprite1 = ColorSprite(200, 250, 100, 100)
sprite2 = ColorSprite(500, 250, 100, 100)
all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

running = True
last_color_change = time.time()
color_change_interval = 1.5
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if time.time() - last_color_change > color_change_interval:
        sprite1.change_color()
        sprite2.change_color()
        last_color_change = time.time()

    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()