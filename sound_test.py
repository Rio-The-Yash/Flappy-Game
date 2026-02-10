import pygame
import os

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()

snd = pygame.mixer.Sound(os.path.join("assets", "hit_top.wav"))
snd.play()
input("Press Enter to quit...")
