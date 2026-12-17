import pygame

pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
Fenster = pygame.display.set_mode(RESOLUTION)
 
#Player
w, h = 200, 200
Player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    Fenster.fill("darkcyan")

    
    Rot = 255

    pygame.draw.rect(Fenster, (Rot, 150, 150), Player )
    Rot = Rot + 1 
    if Rot == 255:
        Rot = 0
    pygame.display.flip()

    


