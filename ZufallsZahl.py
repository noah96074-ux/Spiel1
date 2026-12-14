import pygame
import random

pygame.init()

#Variablen
secretnumber = random.randint(1, 100)
Versuche = 0

print("There is a sceret number between 1 and 100")

# Game loop
while True:

    #Zahl raten
    Eingabe = int(input("Rate"))
    Versuche = Versuche + 1

    #Zahl auswerten
    if Eingabe == secretnumber:
        print("Richtig du hast sie erraten. Du hast....Versuche gebraucht")
        print(Versuche)
    elif Eingabe > secretnumber:
        print("Zu hoch")
    else:
        print("Zu niedrig")

    
