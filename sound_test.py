import pygame
import os

pygame.mixer.pre_init(44100, -16, 2, 512)   # Pre-initialize the mixer for better performance
pygame.init()
pygame.mixer.init()

# Test sound playback
snd = pygame.mixer.Sound(os.path.join("assets", "top_hit.wav"))
snd.play()

# Wait for the sound to finish before quitting
sleep_time = snd.get_length() + 0.1  # Add a small buffer to ensure the sound finishes
pygame.time.delay(int(sleep_time * 1000))  # Delay in milliseconds

# Test another sound
snd = pygame.mixer.Sound(os.path.join("assets", "hit_bottom.wav"))
snd.play()
input("Press Enter to quit...")
