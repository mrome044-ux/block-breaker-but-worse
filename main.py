import pygame as py

py.init()


width, height = 800, 600
screen = py.display.set_mode((width, height))
py.display.set_caption("Pygame Window")


clock = py.time.Clock()


running = True
while running:
   
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    
   
    screen.fill((30, 30, 30))
    
   
    py.display.flip()
    
  
    clock.tick(60)

py.quit()
