import pygame
import random

pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
Fenster = pygame.display.set_mode(RESOLUTION)
 
#Player
w, h = 200, 200
Player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

#fest legen der Variablen für die Farben
red = 29
blue = 100
green = 45
delay = 0

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    Fenster.fill("darkcyan")

    pygame.draw.rect(Fenster, (red, green, blue), Player)
    pygame.display.flip()

    #Farbe zufällig ändern
    if delay % 100 == 0:
        red = red + random.randint(0, 5)
        green = red + random.randint(0, 5)
        blue = blue + random.randint(0, 5)

    if red > 250:
        red = random.randint(0, 200)
    elif green > 245: 
        green = random.randint(0, 200)
    elif blue > 240:
        blue = random.randint(0, 200)      

    delay = delay + 1

    


