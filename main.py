import pygame as py

py.init()

# Set up the display
width, height = 800, 600
screen = py.display.set_mode((width, height))
py.display.set_caption("Pygame Window")

# Set up the clock for managing frame rate
clock = py.time.Clock()

# Main game loop
running = True
while running:
    # Handle events
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    
    # Fill the screen with a color (RGB)
    screen.fill((30, 30, 30))
    
    # Update the display
    py.display.flip()
    
    # Control frame rate (60 FPS)
    clock.tick(60)

py.quit()
