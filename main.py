import pygame as py
import sys
from pygame.cursors import ball
from pygame.event import wait

py.init()


width, height = 800, 600
screen = py.display.set_mode((width, height))
py.display.set_caption("block breaker")

py.Cursor = py.cursors.ball

paddle = py.Rect(300, 540, 180, 20)

circle_x = 400
circle_y = 300
circle_radius = 10
circle_speed_x = 5
circle_speed_y = 5

Gamestate = "waiting"

clock = py.time.Clock()

ball_physics = True   

running = True

def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    text_rect.topleft = (x, y)
    surface.blit(text_obj, text_rect)

#def create_bricks():
    #bricks = []
    #for brick in range]]
        
lives = 3
circle_life_radius1 = 8
circle_life_radius2 = 8
circle_life_radius3 = 8



while running:

   
    if Gamestate == "waiting":
        
        screen.fill((30, 30, 30))

        circle_life_radius1 = 8
        circle_life_radius2 = 8
        circle_life_radius3 = 8
        
        
        py.draw.circle(screen, (255, 255, 255), (15, 15), circle_life_radius1)
        py.draw.circle(screen, (255, 255, 255), (35, 15), circle_life_radius2)
        py.draw.circle(screen, (255, 255, 255), (55, 15), circle_life_radius3)
        
        py.draw.circle(screen, (255, 255, 255), (circle_x, circle_y), circle_radius)
        py.draw.rect(screen, (255, 255, 255), paddle)
        
        
        draw_text("Press SPACE to Start", py.font.SysFont(None, 50), (255, 255, 255), screen, 250, 200)
    
        py.display.flip()
        py.display.update()
        
        key = py.key.get_pressed()
        if key[py.K_SPACE]:
            print("space pressed")
            Gamestate = "playing"
    
    if Gamestate == "gameover":
        screen.fill((30, 30, 30))

        py.draw.circle(screen, (255, 255, 255), (15, 15), circle_life_radius1)
        py.draw.circle(screen, (255, 255, 255), (35, 15), circle_life_radius2)
        py.draw.circle(screen, (255, 255, 255), (55, 15), circle_life_radius3)
        
        draw_text("Game Over!", py.font.SysFont(None, 75), (255, 100, 100), screen, 280, 250)
        draw_text("Press SPACE to Restart", py.font.SysFont(None, 50), (255, 255, 255), screen, 235, 350)
        
        py.display.flip()
        
        key = py.key.get_pressed()
        if key[py.K_SPACE]:
            print("restarting game")
           
            circle_y = 300
            circle_x = 400
            circle_speed_x = 5
            circle_speed_y = 5
            
           
            paddle.x = 300
            paddle.y = 540


            lives -= 1
            if lives == 2:
                circle_life_radius3 = 0
            if lives == 1:
                circle_life_radius2 = 0
            if lives == 0:   
                circle_life_radius1 = 0
                Gamestate = "restart"



    if Gamestate == "restart":
        screen.fill((30, 30, 30))   
        draw_text("You ran out of lives!", py.font.SysFont(None, 75), (255, 100, 100), screen, 280, 250)
        draw_text("Press SPACE to Restart", py.font.SysFont(None, 50), (255, 255, 255), screen, 235, 350)
        start_key = py.key.get_pressed()
        
        if start_key[py.K_SPACE]:
            Gamestate = "waiting"
            lives = 3
            
    if Gamestate == "playing":
        screen.fill((30, 30, 30))

        py.draw.circle(screen, (255, 255, 255), (15, 15), circle_life_radius1)
        py.draw.circle(screen, (255, 255, 255), (35, 15), circle_life_radius2)
        py.draw.circle(screen, (255, 255, 255), (55, 15), circle_life_radius3)
        
        if ball_physics:
            circle_x += circle_speed_x
            circle_y += circle_speed_y
    
            if circle_x <= circle_radius or circle_x >= width - circle_radius:
                circle_speed_x *= -1

            if circle_y <= circle_radius or circle_y >= height - circle_radius:
                circle_speed_y *= -1

            if paddle.colliderect(py.Rect(circle_x - circle_radius, circle_y - circle_radius, circle_radius * 2, circle_radius * 2)):
                circle_speed_y *= -1

        if circle_y >= 560:
            print("game over")
            Gamestate = "gameover"
       
        py.draw.circle(screen, (255, 255, 255), (circle_x, circle_y), circle_radius)
        py.draw.rect(screen, (255, 255, 255), paddle)
  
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

        py.display.flip()

    for event in py.event.get():
        if event.type == py.QUIT:
            running = False


py.quit()
     