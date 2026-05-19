# Assignment 3 by Kashaf Munir, 271060561. 

import pygame
import os
import random
from sys import exit

pygame.init()

# global constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 660
FONT_SIZE = 24
FONT_COLOR = (255, 255, 255)   # white 
SCORE_POS = (20, 20)
LIVES_POS = (20, 50)

window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))   # set up the screen

pygame.display.set_caption("Dodge!")


def create_and_load_image(file_name):    # create a path to the image and load it 
    try:
        current_directory = os.path.dirname(__file__)    # get the directory name 
        image_filename = file_name    # file name here 
        image_path = os.path.join(current_directory, image_filename)   # create the path 
        get_image = pygame.image.load(image_path).convert_alpha()    
        return get_image
    except pygame.error as e:
        print("There was an error loading the image:", e)
        return None


# define a class for the player sprite 

class Character(pygame.sprite.Sprite):

    def __init__(self, image, initial_x, initial_y, scale_factor):
        super().__init__()

        # downscale the image by reducing both the width and height according to the scale factor 

        self.image = pygame.transform.scale(image, (int(image.get_width() * scale_factor), int(image.get_height() * scale_factor)))

        self.rect = self.image.get_rect()  # create rectangle 

        self.rect.center = (initial_x, initial_y)  # set initial position using the rectangle 

        self.screen_width = pygame.display.get_surface().get_width()  # get the screen width so that it can be used to keep the sprite within the screen boundary 


    def move(self):
        mouse_x, _ = pygame.mouse.get_pos()   # get the mouse position, and also ignore the y co-ordinates 
        self.rect.centerx = mouse_x

        if self.rect.left < 0:    # keep the sprite within the window 
            self.rect.left = 0
        elif self.rect.right > self.screen_width:
            self.rect.right = self.screen_width


# define the class for falling objects 

class FallingObject(pygame.sprite.Sprite):
    def __init__(self, image, initial_x, initial_y, scale_factor, speed):
        super().__init__()
        self.image = pygame.transform.scale(image, (int(image.get_width() * scale_factor), int(image.get_height() * scale_factor)))
        self.rect = self.image.get_rect()
        self.rect.center = (initial_x, initial_y)  
        self.speed = speed


# variables initialisation
score = 0
lives = 3


# create a sprite group for falling objects
falling_objects_group = pygame.sprite.Group()


def create_falling_object():
    object_images = ["sword.png", "star.png", "rock.png"]   # list of falling objects 
    image_filename = random.choice(object_images)  # randomly select a falling object from the list

    image = create_and_load_image(image_filename)   

    if image is not None:   # if image found and loaded 
        initial_x = random.randint(0, SCREEN_WIDTH)   # get a random x position
        initial_y = random.randint(-100, -50)   # get a random y position 
        scale_factor = 0.2  
        speed = random.randint(3, 5)   # get a random speed 
        falling_object = FallingObject(image, initial_x, initial_y, scale_factor, speed)  # create an object of FallingObject class 
        falling_objects_group.add(falling_object) # add it to the group of sprites 

def update_falling_objects():
    for falling_object in falling_objects_group:
        falling_object.rect.y += falling_object.speed    # move the object by adding the speed to the y value 
        if falling_object.rect.top > SCREEN_HEIGHT:
            falling_object.kill()   # get rid of the object that passes through the screen


            global score
            score += 1

# check collisions between character and falling objects

def check_collisions():
    global lives
    for falling_object in falling_objects_group:
        if character.rect.colliderect(falling_object.rect):   # if two rectangles touch, there is a collision 
            lives -= 1
            falling_object.kill()   # get rid of the object if it has collided with the character 


def draw_stats():
    font = pygame.font.SysFont(None, FONT_SIZE)
    score_text = font.render(f"Score: {score}", True, FONT_COLOR)   # AA the font too 
    lives_text = font.render(f"Lives: {lives}", True, (255, 0, 0))
    window.blit(score_text, SCORE_POS)   # blit it onto the screen using the SCORE_POS position 
    window.blit(lives_text, LIVES_POS)

# load character image 

character_image = create_and_load_image("ghost.png")
if character_image is None:
    pygame.quit()
    exit("Failed to load character image. Exiting game.")

# load background image

background_image = create_and_load_image("game background.jpg")
if background_image is None:
    pygame.quit()
    exit("Failed to load background image. Exiting game.")


# create the Character object
character = Character(character_image, 40, 520, 0.8)  # arguments = image, x and y positions, scale factor 


all_sprites = pygame.sprite.Group()
all_sprites.add(character)

# main loop

clock = pygame.time.Clock()
running = True
game_over = False
while running:
    clock.tick(60)  # limit frame rate to 60 FPS

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if lives <= 0:
        game_over = True

    if game_over:
        window.fill((0, 0, 0))  
        font = pygame.font.SysFont(None, 64)   # default font 
        game_over_text = font.render("Game Over", True, (255, 0, 0))
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))  # center the text 
        window.blit(game_over_text, text_rect)   # blit the text
        pygame.display.flip()
        continue  # skip the rest of the game loop if game over

    # create new falling objects at random intervals
    if random.randint(0, 100) < 4:     # 4/100 = 0.04 probability of creating a falling object 
        create_falling_object()

   
    character.move()
    update_falling_objects()
    check_collisions()

    # draw everything
    window.blit(background_image, (0, 0))
    draw_stats()  
    all_sprites.draw(window)
    falling_objects_group.draw(window)
    pygame.display.flip()

pygame.quit()
exit()

