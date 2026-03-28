import pygame
import sys

# Initialize Pygame
pygame.init()

# Window size
width, height = 500, 500
screen = pygame.display.set_mode((width, height))

# Set window caption
pygame.display.set_caption("My first game screen")

# Background color (grey)
grey = (58, 58, 58)
screen.fill(grey)

# Load and scale the image
image = pygame.image.load("image.png")  # replace with your image file
image = pygame.transform.scale(image, (300, 300))

# Get the rectangle of the image and center it
image_rect = image.get_rect(center=(width//2, height//2))

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw the image on the screen
    screen.fill(grey)  # fill background each frame
    screen.blit(image, image_rect)
    
    # Update the display
    pygame.display.update()

# Quit Pygame
pygame.quit()
sys.exit()
