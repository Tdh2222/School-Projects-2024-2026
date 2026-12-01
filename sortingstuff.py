import pygame
import math
import random

#back to real programming, at last
#the goal is to generate a bunch of lines and then sort them in pygame

pygame.init()

#SCREEN_WIDTH = 1600
#SCREEN_HEIGHT = 800

#chat gpt code:

screen = pygame.display.set_mode((800, 600))
                                                                          

# Define a function to create rectangles
def generate_rectangles(num_rects, screen_width, screen_height):
    rects = []
    column_width = screen_width // num_rects  # even spacing
    for i in range(num_rects):
        x = i * column_width
        width = random.randint(20, column_width - 10)  # varied width
        height = random.randint(100, screen_height)  # random height
        y = 0  # starts from top
        rects.append(pygame.Rect(x, y, width, height))
    return rects

# Generate rectangles
rectangles = generate_rectangles(10, 800, 600)

# Draw
screen.fill((255, 255, 255))

for rect in rectangles:
    pygame.draw.rect(screen, (0, 0, 255), rect)  # blue rectangles

pygame.display.flip()


#screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#SortableList = []


run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    
    pygame.display.update()


pygame.quit()
