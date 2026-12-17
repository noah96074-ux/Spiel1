import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)
Fenster = pygame.display.set_mode(RESOLUTION)

#Player
Player = pygame.Rect(0, 0, 100, 100)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    Fenster.fill("darkcyan")
    pygame.draw.rect(Fenster, (0, 255, 150), Player )
    pygame.display.flip()

    


