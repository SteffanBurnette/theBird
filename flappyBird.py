import pygame
import sys
import random

#Creating a window for the game
GAME_WIDTH = 360
GAME_HEIGHT = 640

#bird position
bird_x = GAME_WIDTH/8
bird_y = GAME_HEIGHT/2
#Scaling the bird image down
bird_width = 34 #17/12 - The image ratio
bird_height = 24

class Bird(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, bird_x, bird_y, bird_width, bird_height)
        self.img = img


#Pipe class
pipe_x = GAME_WIDTH
pipe_y = 0
pipe_width = 64
pipe_height = 512

#A class that represents the pipe
class Pipe(pygame.Rect):
    def __init__(self, img):
        pygame.Rect.__init__(self, pipe_x, pipe_y, pipe_width, pipe_height)
        self.img = img
        #Every time the bird passes the pipe this will be flipped to True
        self.passed = False 

    


#Game assets
background_image = pygame.image.load("flappybirdbg.png")
bird_image = pygame.image.load("flappybird.png")
#Scaling the image to make it smaller
bird_image = pygame.transform.scale(bird_image, (bird_width, bird_height))
top_pipe_image = pygame.image.load("toppipe.png")
top_pipe_image = pygame.transform.scale(top_pipe_image, (pipe_width, pipe_height))
bottom_pipe_image = pygame.image.load("bottompipe.png")
bottom_pipe_image = pygame.transform.scale(bottom_pipe_image, (pipe_width, pipe_height))



#game logic
bird = Bird(bird_image)
#Unlike the bird, we can have multiple pipes
pipes = []
velocity_x = -2 #2 pixels to the left, controls the speed of the pipes
velocity_y = 0 #Will be used to change the position of the bird
gravity = 0.4 #Will add gravity to velocity_y every frame
score = 0
game_over = False

def draw():
    #The origin is (0, 0) and always starts in the top left corner
    window.blit(background_image, (0, 0))
    #Drawing the bird
    window.blit(bird.img, bird) #The bird class is a rectangle

    #Drawing the pipes
    for pipe in pipes:
        window.blit(pipe.img, pipe)

    text_str = str(int(score))
    if game_over:
        text_str = "GAME OVER: " + text_str
    text_font = pygame.font.SysFont("Comic Sans MS", 45)
    text_render = text_font.render(text_str, True, "white")
    window.blit(text_render, (5, 0))

#Updates the x and y positions 
def move():
    global velocity_y
    global score, game_over
    velocity_y += gravity
    #Controlling the birds movements
    bird.y += velocity_y
    bird.y = max(bird.y, 0) #Stops the bird from going off the screen

    #Game over logic
    if bird.y > GAME_HEIGHT:
        game_over = True
        return

    for pipe in pipes:
        pipe.x += velocity_x

        if not pipe.passed and bird.x > pipe.x + pipe.width:
            score += 0.5  #0.5 because there are two pipes
            pipe.passed = True

        #If the bird collides with a pipe it is game over
        if bird.colliderect(pipe):
            game_over = True
            return

    #Removes the pipe once it is off the screen (once the bird has passed it)
    while len(pipes) > 0 and pipes[0].x < -pipe_width:
        pipes.pop(0)


"""
Handles the creation of various pipes
Will have to create two pipes at a time: bottom pipe + top pipe
Will call create_pipes() every 1.5 seconds
"""
def create_pipes():
    random_pipe_y = pipe_y - pipe_height/4 - random.random() * (pipe_height/2)

    opening_space = GAME_HEIGHT/4
    
    #Top pipe
    top_pipe = Pipe(top_pipe_image)
    top_pipe.y = random_pipe_y
    pipes.append(top_pipe)

    #Bottom pipe
    bottom_pipe = Pipe(bottom_pipe_image)
    bottom_pipe.y = top_pipe.y + top_pipe.height + opening_space
    pipes.append(bottom_pipe)


    print(len(pipes)) #Debugging


#Initializes pygame module
pygame.init()
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Flappy Bird") #Creates the window

#Creating a clock to control the games refresh rate (rps)
clock = pygame.time.Clock()


create_pipes_timer = pygame.USEREVENT + 0
pygame.time.set_timer(create_pipes_timer, 1500) #marks every 1.5 seconds



#Creating the game loop
while True:
    
    #Events - Any type of input
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #The x button in the top right corner
            pygame.quit() #Terminates pygame
            sys.exit() #Terminates the program
        
        if event.type == create_pipes_timer and not game_over:
            create_pipes()

        #Whenever the player presses a key, this will trigger
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_x, pygame.K_UP):
                #If the user clicks the space bar, x key or up arrow
                #this conditional will trigger
                velocity_y = -6

                #Logic to restart game once game over
                #Clicking on any of the keys avove will reset the game
                if game_over:
                    bird.y = bird_y
                    pipes.clear()
                    score = 0
                    game_over = False
                    velocity_x = -2
                

   #Dynamically controls game dificulty based on score 
    if score >= 40:
        velocity_x = -10
    elif score >= 30:
        velocity_x = -8
    elif score >= 20:
        velocity_x = -6
    elif score >= 10:
        velocity_x = -4


    if not game_over:
        #Moves and draws repeatedly
        move()
        draw() #Drawing the image
        #Refreshes the window & updates the display
        #Every movement/action while update the screen to reflect them
        pygame.display.update()
        clock.tick(60) #60 fps 


