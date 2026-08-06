import pygame as pg, sys, random as rand

def opponent_ai():
    #movement ai
    if opponent.top <= ball.y:
        opponent.y += opponent_speed
    if opponent.bottom >= ball.y:
        opponent.y -= opponent_speed
    
    #basic collision detection for opponent
    if opponent.top <= 0:
       opponent.top = 0 
    if opponent.bottom >= screen_height:
       opponent.bottom = screen_height

def player_animation():
    #actually MOVING player
    player.y += player_speed
    
    #basic collision for player
    if player.top <= 0:
       player.top = 0 
    if player.bottom >= screen_height:
       player.bottom = screen_height

def ball_animation():
    global ball_speed_x, ball_speed_y #fixes out of scope
    
    #animation
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    #basic collision for sides of screen
    if ball.top <= 0 or ball.bottom >= screen_height: 
        ball_speed_y *= -1
    if ball.left <= 0 or ball.right >= screen_width: 
        #ball_speed_x *= -1
        ball_restart() #ONLY WHEN IT COLLIDES WITH LEFT/RIGHT SIDES

    #player and opponent collision
    if ball.colliderect(player) or ball.colliderect(opponent):
        ball_speed_x *= -1

def ball_restart():
    global ball_speed_x, ball_speed_y
    ball.center = (screen_width/2, screen_height/2)
    ball_speed_y *= rand.choice((1,-1))
    ball_speed_x *= rand.choice((1,-1))

#setup
pg.init()   #Initialises pygame module ALWAYS NEEDED!
clock = pg.time.Clock()

#create window
screen_width = 1280
screen_height = 960
screen = pg.display.set_mode((screen_width, screen_height))  #creates DISPLAY SURFACE object
pg.display.set_caption("Pong")

#rectangles for object game objs
ball = pg.Rect(screen_width/2 - 15, screen_height/2 - 15, 30, 30)
player = pg.Rect(screen_width - 20, screen_height/2 - 70, 10, 140)
opponent = pg.Rect(10, screen_height/2 - 70, 10, 140)

#colours
bg_colour = pg.Color("grey12")
light_grey = (200, 200, 200)

#speeds
ball_speed_x = 7 * rand.choice((1,-1))
ball_speed_y = 7 * rand.choice((1,-1))
player_speed = 0
opponent_speed = 7

#game loop
while True:
    #poll for pygame event ie INPUTS (mouse + keystrokes)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()    #Uninitialises pygame module
            sys.exit()   #Closes window 
        #Keystrokes
        if event.type == pg.KEYDOWN:
        #NB only changing speeds val indicating SHOULD move 
            if event.key == pg.K_DOWN:
                player_speed += 7
            if event.key == pg.K_UP:
                player_speed -= 7
        if event.type == pg.KEYUP:
            if event.key == pg.K_DOWN:
                player_speed -= 7
            if event.key == pg.K_UP:
                player_speed += 7

    ball_animation()
    player_animation()
    opponent_ai()
    
    #visuals
    screen.fill(bg_colour) #sets background colour
    pg.draw.rect(screen, light_grey, player)
    pg.draw.rect(screen, light_grey, opponent)
    pg.draw.ellipse(screen, light_grey, ball)
    pg.draw.aaline(screen, light_grey, (screen_width/2, 0) , (screen_width/2, screen_height))

    #update window (Refresh)
    pg.display.flip()  #Updates/Refreshes the entire window making changes visible 
    clock.tick(60)    #Limits how fast the loop runs -> 60fps (else runs as fast as possible)

"""
Surfaces
> Area where shapes are drawn onto 

1. Display surface 
    - Main surface 
    - Only ONE

2. Regular surface 
    - smaller indepent surface
    - can have multiple 
    - must be attached to Display Surface

3. Rectangles
    - put around shapes & regular surfaces
    - makes it easier to manipulate them
    - x, y , width , height
    - x, y always at TOP LEFT CORNER (see placing in middle)

Drawing 
> Draw diff shapes to particular surface

4. Draw
    - pg.draw.___.(surface, color, rect)
    - ___ = obj we want to draw eg rect, ellipse, etc
    - NB Drawn in order called, first is at the bottom the rest are drawn ontop of each other, last is at the top

5. Colours
    - tuple of RGB (red, green, blue)
    - 0 = absence
    - 255 = Pure colour
    OR
    - pygame.color("name")
    
Animation
> Create movement

6. Animation Flow:
    - Define SPEED ie how many pixels to move obj every frame
    NB EVERY OBJ NEEDS A SPEED
    - Define Rect 
    - *** Add incremental changes ***
    - Draw Rect

7. Influencing Rects
    - Pygame has a bunch of nice methods, eg topleft, topright, top, left, right, centre, etc
    - Any change moves the WHOLE rect

Collisions 
> When one obj collides with another

8. Screen Boundaries
    - reverse speed along vertcial AND horizontal axis during collision
    - NB USE >= / <= because smt it will align excatly others its might go over

9. Rect Collisions
    - rect1.colliderect(rect2)
    No collision: returns false
    Collision: returns true
    
Scopes Recap

10. 2 Scopes
    - Global: accesible anywhere
    - Local: only available to the function where it is defined

11. Avoid global 
    - use return statements
    - use a class

Input 
> mouse and keystrokes

12. Keystrokes
    - Button has been pressed = START Movement
    - Button has been released = STOP Movement
    NB Done INSIDE pygame poll events loop
    Note immediately changing players y val = constantly pushing the key to move

    - FLOW:
    1. check event.type = KEY_DOWN (ANY KEY HAS BEEN PRESSED DOWN)
    2. check event.key = K_DOWN -> Nested if (HANDLE WHAT TO DO FOR EACH DIFF KEY THAT COULD HAVE BEEN PRESSED DOWN)
    3. Player movement logic:
        = Declare player speed var set it to 0
        = add this speed to the player on every frame
        = no button pressed: speed = 0 -> SO NO MOVEMENT
        = button pressed: player speed becomes +ve or -ve -> MOVEMENT 
        (becuase of that particular iteration the speed becomes 7 causing player to move)

Opponent AI

13. logic
    - Opponents top above ball = move down
    - Opponents bottom below ball = move up 
    - speed dtms opponent difficulty

Ball Reset

14. logic
    - ball hits left/right wall -> return to center

Tips: Keep loop clean!!!
Put all game logic in functions
"""

