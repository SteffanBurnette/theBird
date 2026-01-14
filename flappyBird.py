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


#Game assets
background_image = pygame.image.load("flappybirdbg.png")
bird_image = pygame.image.load("flappybird.png")
#Scaling the image to make it smaller
bird_image = pygame.transform.scale(bird_image, (bird_width, bird_height))
top_pipe_image = pygame.image.load("toppipe.png")
top_pipe_image = pygame.transform.scale(top_pipe_image, (pipe_width, pipe_height))
bottom_pipe_image = pygame.image.load("bottompipe.png")



#game logic
bird = Bird(bird_image)

def draw():
    #The origin is (0, 0) and always starts in the top left corner
    window.blit(background_image, (0, 0))
    #Drawing the bird
    window.blit(bird.img, bird) #The bird class is a rectangle


#Initializes pygame module
pygame.init()
window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Flappy Bird") #Creates the window

#Creating a clock to control the games refresh rate (rps)
clock = pygame.time.Clock()

#Creating the game loop
while True:
    #Events - Any type of input
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #The x button in the top right corner
            pygame.quit() #Terminates pygame
            sys.exit() #Terminates the program


    draw() #Drawing the image
    #Refreshes the window & updates the display
    #Every movement/action while update the screen to reflect them
    pygame.display.update()
    clock.tick(60) #60 fps


