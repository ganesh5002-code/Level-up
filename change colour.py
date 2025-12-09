import pygame
import random

pygame.init()

screen_height, screen_width = 600, 700

blue = pygame.Color('blue')
green = pygame.Color('green')
aqua = pygame.Color('aqua')
orange = pygame.Color('orange')
yellow = pygame.Color('yellow')
colour_list = [blue, green, aqua, orange, yellow]

change_sprite_colour = pygame.USEREVENT + 1

screen =  pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Colour sprite changing event")

pygame.time.set_timer(change_sprite_colour, 1000)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, colour, width, height, x, y ):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(colour)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.colour = colour

    def change_colour(self):
        new_colour = (random.choice(colour_list))
        self.image.fill(new_colour)

sprite1 = Sprite(blue, 50, 50, 100, 250)
sprite2 = Sprite(yellow, 50, 50, 400, 250)
all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1)
all_sprites.add(sprite2)

done = False
clock = pygame.time.Clock()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == change_sprite_colour:
            sprite1.change_colour()
            sprite2.change_colour()
    
    screen.fill(pygame.Color('Turquoise'))
    all_sprites.draw(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()