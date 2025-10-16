import pygame as py

py.init()


width, height = 800, 600
screen = py.display.set_mode((width, height))
py.display.set_caption("block breaker")


paddle = py.Rect(300, 540, 180, 20)

circle_x = 400
circle_y = 300
circle_radius = 10
circle_speed_x = 5
circle_speed_y = 5

Gamestate = "waiting"

clock = py.time.Clock()


running = True
while running:
    

   
    while Gamestate == "waiting":

        screen.fill((30, 30, 30))
    
        py.display.flip()
        py.display.update()

        py.draw.circle(screen, (255, 255, 255), (circle_x, circle_y), circle_radius)
        py.draw.rect(screen, (255, 255, 255), paddle)

        
        key = py.key.get_pressed()
        if key[py.K_SPACE]:
            Gamestate = "playing"
    
    if Gamestate == "playing":
        circle_x += circle_speed_x
        circle_y += circle_speed_y
    
        if circle_x <= circle_radius or circle_x >= width - circle_radius:
            circle_speed_x *= -1
       
        
        
      
        clock.tick(60)
    
        key = py.key.get_pressed()
        if key[py.K_LEFT]:
            paddle.x -= 5
        if key[py.K_RIGHT]:
            paddle.x += 5
    
        if paddle.x < 0:
            paddle.x = 0
        if paddle.x > width - paddle.width:
            paddle.x = width - paddle.width
    

    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    
py.quit()
