import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)
Fenster = pygame.display.set_mode(RESOLUTION)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    Fenster.fill("silver")

    pygame.display.flip()
    
