import pygame
import random

# Initialize pygame
pygame.init()

width = 600
height = 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Smooth Snake Game by Kumuthavalli")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)

# Snake settings
block = 20          
speed = 5           

# Fonts
font = pygame.font.SysFont("comicsansms", 24)
msg_font = pygame.font.SysFont("comicsansms", 30)

# Functions
def show_score(score):
    text = font.render("Score: " + str(score), True, black)
    win.blit(text, [10, 10])

def show_instructions():
    msg = font.render("🕹 Use Arrow Keys | 🍏 Eat Green | Q - Quit", True, black)
    win.blit(msg, [10, 40])

def draw_snake(snake_list):
    for segment in snake_list:
        pygame.draw.rect(win, black, [segment[0], segment[1], block, block])

def message(msg, color):
    mesg = msg_font.render(msg, True, color)
    win.blit(mesg, [width // 6, height // 3])

# Main game loop
def game_loop():
    game_over = False
    game_close = False

    x = width // 2
    y = height // 2
    x_change = block  # Auto move right
    y_change = 0

    snake = []
    length = 1

    food_x = round(random.randrange(0, width - block) / 20.0) * 20.0
    food_y = round(random.randrange(0, height - block) / 20.0) * 20.0

    clock = pygame.time.Clock()

    while not game_over:
        while game_close:
            win.fill(white)
            message("Game Over! Press C to Play Again or Q to Quit", red)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    elif event.key == pygame.K_c:
                        game_loop()

        # Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -block
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = block
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -block
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = block
                    x_change = 0

        # Wall hit
        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        x += x_change
        y += y_change

        win.fill(white)
        pygame.draw.rect(win, green, [food_x, food_y, block, block])

        head = [x, y]
        snake.append(head)

        if len(snake) > length:
            del snake[0]

        for segment in snake[:-1]:
            if segment == head:
                game_close = True

        draw_snake(snake)
        show_score(length - 1)
        show_instructions()
        pygame.display.update()

        # Eat food
        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, width - block) / 20.0) * 20.0
            food_y = round(random.randrange(0, height - block) / 20.0) * 20.0
            length += 1

        clock.tick(speed)

    pygame.quit()
    quit()

# Start game
game_loop()